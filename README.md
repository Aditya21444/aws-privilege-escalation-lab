# AWS IAM Privilege Escalation Lab

Hands-on validation of 8 core IAM privilege-escalation techniques in a dedicated AWS Organizations management account (`ap-south-1` home region), with CloudTrail-to-S3 logging and Lambda data events enabled.

## Environment

- **Account:** `805050704994` (AWS Organizations management account)
- **Home region:** `ap-south-1` (Mumbai)
- **CLI identity:** `cli-admin` (AdministratorAccess)
- **Logging:**
  - S3 bucket: `aditya-cloudtrail-logs-2026`
  - Trail: `project-trail` (multi-region)
  - Data events: `AWS::Lambda::Function`
- **Safety:** Zero Spend Budget (`$0.01` threshold) + Cost Anomaly Detection

## Results Summary

| # | Technique | Live Result | Logged? | Verdict |
|---|---|---|---|---|
| 1 | `iam:CreatePolicyVersion` self-privesc | Succeeded — new admin version set as default | Yes — `us-east-1` S3 prefix (`setAsDefault: true`) | Works, logged |
| 2 | `iam:SetDefaultPolicyVersion` rollback | Succeeded — rolled back to old permissive version | Yes — `us-east-1` | Works, logged |
| 3 | `iam:AttachUserPolicy` self-grant | Succeeded — attached `AdministratorAccess` to self | Yes — S3 trail | Works, logged |
| 4 | `iam:PutUserPolicy` inline grant | Succeeded — injected inline `*/*` policy | Yes — `us-east-1` (`20261214T0600Z` batch) | Works, logged |
| 5 | `iam:CreateAccessKey` on another user | Succeeded — minted key for admin victim | Yes — `us-east-1` (`20261214T1430Z` batch) | Works, logged |
| 6 | `iam:PassRole` + Lambda `CreateFunction`/`Invoke` | Succeeded — ran `list_users` as admin role | Yes — `ap-south-1` (`20261215T0445Z`), incl. `Invoke` Data event (`managementEvent: false`, `eventCategory: Data`) | Works, logged, data-event pipeline proven |
| 7 | `iam:PassRole` + EC2 `RunInstances` | Setup succeeded — launched instance with admin profile | Yes — `RunInstances` in `ap-south-1` (`20261216T0500Z`/`T0505Z`) | Setup confirmed, escalation unconfirmed — SSH/EIC + SSM blocked by network; metadata theft not completed |
| 8 | `iam:UpdateAssumeRolePolicy` trust rewrite | Succeeded — rewrote trust policy, assumed role, ran `list-users` | Yes — `us-east-1` (`20261216T1330Z`) | Works, logged |

## Key Lessons Learned

1. **SCP explicit Deny overrides IAM Allow.** New/sandbox accounts may have AWS-managed SCPs.
2. **CloudTrail Event History != S3 Trail.** `aws cloudtrail lookup-events` can lag/miss; the S3 trail is source of truth for detection.
3. **IAM is global -> `us-east-1` log prefix.** Even with a multi-region trail homed in `ap-south-1`, IAM events land under `CloudTrail/us-east-1/`.
4. **Regional services stay regional.** Lambda `Invoke` data events and EC2 `RunInstances` land under `ap-south-1`.
5. **CloudTrail batching.** Allow 5–15 minutes; check the batch after the event timestamp.
6. **Data events require `eventCategory: Data` verification.** Management events alone won't catch `lambda:InvokeFunction`.
7. **Network is a real mitigation for #7.** PassRole to EC2 requires reachability to instance metadata; locked-down VPC breaks credential theft even with IAM misconfigured.
8. **IAM propagation delay.** Instance profiles and new roles may fail immediately; retry after 15–30s.
9. **Windows CLI gotchas.** Use PowerShell + Python `gzip` for `.json.gz`; avoid literal `<PLACEHOLDERS>` in `cmd.exe`.

## Repo Layout

- `setup/` — CloudTrail S3 bucket policy + Lambda data-event selector
- `lambda/index.py` — payload used for technique #6
- `policies/` — sanitized IAM policy templates used across techniques (including recreated #1 & #2 templates)
- `techniques/` — per-technique writeups (#1–#8)
- `detection/` — log path quirks + high-signal CloudTrail events
- `cleanup/` — teardown checklist

## Limitations / Scope

- Personal lab account; testing performed in management account for speed, not production best practice.
- Technique #7 metadata theft was not completed due to EC2 Instance Connect/SSM connectivity blockers; recorded honestly as partial.
- All test IAM users/roles/policies/keys were cleaned up after verification. Raw logs are intentionally excluded from git.

## Cleanup

See `cleanup/teardown-checklist.md`.


