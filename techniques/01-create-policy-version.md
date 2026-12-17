# #1 CreatePolicyVersion Self-Privilege-Escalation

## Vulnerability
A principal with `iam:CreatePolicyVersion` on a policy attached to itself can create a new, more permissive version and set it as default.

## Setup
- User: `t1`
- Policy: `t1-attached`
- Initial policy allows only `CreatePolicyVersion` / `ListPolicyVersions` on `t1-attached`.

## Exploit
- Create new admin policy version with `--set-as-default`.

## Verification
- `aws iam list-users --profile t1` fails before escalation; succeeds afterward.

## Logging
- IAM is global -> `us-east-1` S3 prefix.
- Event: `CreatePolicyVersion`, request parameter `setAsDefault: true`.

## Remediation
Restrict `iam:CreatePolicyVersion` to trusted administrators on policies that grant meaningful access. Where a principal must manage its own policy's versions for automation purposes, scope the permission narrowly and alert on any `CreatePolicyVersion` call where `setAsDefault` is `true`.

