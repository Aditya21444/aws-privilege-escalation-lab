# #4 PutUserPolicy Inline Grant

## Vulnerability
`iam:PutUserPolicy` on self lets attacker inject an inline policy with `Action: "*"`, `Resource: "*"`.

## Setup
- User: `privesc-test-02`
- Policy: `privesc-test-02-policy.json` allowing `PutUserPolicy` on self.
- Inline admin policy: `admin-inline-policy.json`.

## Exploit
- `aws iam put-user-policy` with inline `*/*`.

## Verification
- `get-user-policy` shows admin JSON.
- `list-users` under restricted profile succeeds.

## Logging
- IAM global -> `us-east-1` S3 prefix (`20261214T0600Z` batch).
