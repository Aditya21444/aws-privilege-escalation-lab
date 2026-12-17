# #7 PassRole + EC2 RunInstances

## Vulnerability
`iam:PassRole` to EC2 + `ec2:RunInstances` lets an attacker launch an instance with an admin instance profile and attempt credential theft via instance metadata.

## Setup
- Role: `ec2-admin-role` (AdministratorAccess), instance profile `ec2-admin-profile`.
- Attacker: `privesc-test-07` (`PassRole` + `RunInstances`).
- Launched `t3.micro` with the profile attached.

## Result
- **IAM misconfiguration confirmed:** `RunInstances` succeeded with overprivileged `ec2-admin-profile`.
- **Credential theft NOT confirmed:** EC2 Instance Connect (SSH) and SSM Session Manager both failed (`TargetNotConnected`) due to network reachability. Metadata fetch not completed.
- Verdict: **Setup confirmed, escalation unconfirmed.**

## Logging
- `RunInstances` confirmed in `ap-south-1` batch `20261216T0500Z`/`T0505Z`.
- Metadata service fetches are not logged by CloudTrail; network reachability is a separate mitigation layer.
