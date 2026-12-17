# #5 CreateAccessKey on Another User

## Vulnerability
Low-priv user allowed `iam:CreateAccessKey` on a higher-priv user can mint credentials and assume victim's permissions.

## Setup
- Attacker: `privesc-test-03` (allowed `CreateAccessKey` only on victim)
- Victim: `privesc-victim-01` (AdministratorAccess)

## Exploit
- Attacker runs `aws iam create-access-key --user-name privesc-victim-01 --profile privesc-test-03`.
- Configure stolen key as `privesc-victim-01-stolen`.

## Verification
- `aws iam list-users --profile privesc-victim-01-stolen` succeeds.

## Logging
- IAM global -> `us-east-1` S3 prefix (`20261214T1430Z` batch).
- Event shows caller `privesc-test-03`, victim in `requestParameters.userName`.

## Remediation
Scope `iam:CreateAccessKey` so a principal can only create keys for itself, never for another user. Alert whenever the `userIdentity` of a `CreateAccessKey` event differs from the `requestParameters.userName` it targets -- that mismatch is the signal of credential theft.

