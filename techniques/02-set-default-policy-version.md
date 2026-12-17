# #2 SetDefaultPolicyVersion Rollback Abuse

## Vulnerability
If an old policy version was permissive and still exists, a principal with `iam:SetDefaultPolicyVersion` can roll back the active default to that version.

## Setup
- Policy has multiple versions: old permissive v1, current restrictive v2.
- Attacker has `iam:SetDefaultPolicyVersion` on that policy.

## Exploit
- Roll back default version to the permissive one.

## Verification
- `list-users` denied under restrictive default; succeeds after rollback.

## Logging
- IAM global -> `us-east-1` S3 prefix.
- Event: `SetDefaultPolicyVersion` with version ID rolled back.

## Remediation
Restrict `iam:SetDefaultPolicyVersion` to trusted administrators, and periodically prune old policy versions so a permissive version can't be rolled back to later. Alert on any `SetDefaultPolicyVersion` call that restores a version broader than the current default.

