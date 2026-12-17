# #8 UpdateAssumeRolePolicy Trust Rewrite

## Vulnerability
`iam:UpdateAssumeRolePolicy` on a role lets attacker rewrite trust policy to trust themselves, then assume the role.

## Setup
- Role: `role-to-hijack` (AdminAccess, trusts only `ec2.amazonaws.com`)
- Attacker: `privesc-test-08` (`UpdateAssumeRolePolicy` + `sts:AssumeRole` on role)

## Positive Control
- Before rewrite: `sts:AssumeRole` returns AccessDenied.

## Exploit
- `aws iam update-assume-role-policy` with `new-trust-policy.json`.
- `sts:AssumeRole` now succeeds and returns temporary creds.

## Verification
- Use temporary creds to run `aws iam list-users` — succeeds.

## Logging
- IAM global -> `us-east-1` S3 prefix (`20261216T1330Z` batch).
- Events: `UpdateAssumeRolePolicy` and `AssumeRole`.

## Remediation
Restrict `iam:UpdateAssumeRolePolicy` to trusted administrators. Treat any trust-policy modification as a sensitive change requiring review, and alert whenever a role's trust policy is updated to add a new IAM user or role principal, especially when followed shortly by an `AssumeRole` call from that same principal.

