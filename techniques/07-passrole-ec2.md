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

## Remediation
Scope `iam:PassRole` with an `iam:PassedToService` condition for EC2, and avoid attaching highly privileged instance profiles to instances launched by non-administrative principals. Restrict network reachability to instances (no public IP, restrictive security groups, IMDSv2 required) as a second layer of defense -- this lab's own result shows that network controls can block credential theft even when the IAM misconfiguration is present. Alert on `RunInstances` calls that attach an administrative instance profile.

