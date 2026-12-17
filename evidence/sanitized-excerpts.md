# Sanitized Evidence Excerpts

Raw `.json.gz` logs and credentials are excluded from git.

## #1 CreatePolicyVersion
- Caller: `t1`, Region prefix: `us-east-1`
- Key detail: `"setAsDefault": true`
- New admin version of `t1-attached` set active; `list-users` succeeded.

## #6 PassRole + Lambda Invoke (Data event)
- Caller: `privesc-test-06`, Region: `ap-south-1`, batch `20261215T0445Z`
- Key detail: `"managementEvent": false`, `"eventCategory": "Data"`
- Also `AssumeRole` by `lambda.amazonaws.com` for `lambda-admin-role`.

## #8 UpdateAssumeRolePolicy trust rewrite
- Caller: `privesc-test-08`, Region prefix: `us-east-1`, batch `20261216T1330Z`
- Trust rewritten to trust `privesc-test-08`; subsequent `AssumeRole` succeeded and temp creds were used to call `iam:ListUsers`.


