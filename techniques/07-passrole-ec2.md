# #7 PassRole + EC2 RunInstances

## Vulnerability
`iam:PassRole` to EC2 + `ec2:RunInstances` lets attacker launch instance with admin instance profile and steal role credentials via metadata.

## Setup
- Role: `ec2-admin-role` (AdministratorAccess), instance profile `ec2-admin-profile`.
- Attacker: `privesc-test-07` (`PassRole` + `RunInstances`).
- Launched `t3.micro` with instance profile.

## Result
- Setup succeeded: `RunInstances` succeeded with admin profile attached.
- Escalation unconfirmed: EC2 Instance Connect failed (SSH), SSM Session Manager returned `TargetNotConnected`.
- Recorded as partial/setup-confirmed rather than works.

## Logging
- `RunInstances` confirmed in `ap-south-1` S3 batch `20261216T0500Z`/`T0505Z`.
- Network reachability is a separate mitigation layer.
