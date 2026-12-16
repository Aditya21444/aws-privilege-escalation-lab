# CloudTrail Detection Notes

## Log Location Quirks
- **IAM (global):** `s3://<bucket>/AWSLogs/805050704994/CloudTrail/us-east-1/...`
- **Lambda / EC2 (regional):** `s3://<bucket>/AWSLogs/805050704994/CloudTrail/ap-south-1/...`
- **Lambda Invoke data events:** `eventCategory: "Data"`, `managementEvent: false`

## High-Signal Events

| Event | Suspicious Indicator |
|---|---|
| `CreatePolicyVersion` | `requestParameters.setAsDefault == true` on a policy attached to caller |
| `SetDefaultPolicyVersion` | Rollback to an older version ID with broader permissions |
| `AttachUserPolicy` | Caller attaches `AdministratorAccess` to self |
| `PutUserPolicy` | Inline policy with `Action: "*"`, `Resource: "*"` |
| `CreateAccessKey` | `userIdentity` != `requestParameters.userName` (user A mints key for user B) |
| `PassRole` + `CreateFunction` / `RunInstances` | Low-priv principal passes admin role to compute service |
| `UpdateAssumeRolePolicy` | Trust policy modified to add an IAM user/role principal unexpectedly |
| `AssumeRole` | Immediately follows `UpdateAssumeRolePolicy` by same principal |
