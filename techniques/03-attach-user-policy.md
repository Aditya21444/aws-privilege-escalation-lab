# #3 AttachUserPolicy Self-Grant

## Vulnerability
`iam:AttachUserPolicy` on self without restricting which policy can attach `AdministratorAccess`.

## Setup
- User: `privesc-test-01`
- Policy: `privesc-test-policy.json` allowing `AttachUserPolicy` on self.

## Exploit
- Attach `arn:aws:iam::aws:policy/AdministratorAccess` to itself.

## Verification
- `list-attached-user-policies` shows AdministratorAccess.
- `list-users` under restricted profile succeeds.

## Logging
- `AttachUserPolicy` found in S3 trail (`ap-south-1` batch `20261213T1405Z`).

## Remediation
Avoid granting `iam:AttachUserPolicy` (or `AttachRolePolicy`) on a principal's own identity. Where self-management is required, use a permission boundary that caps the maximum attachable policy, and alert whenever `AttachUserPolicy` targets `AdministratorAccess` or another highly privileged policy.

