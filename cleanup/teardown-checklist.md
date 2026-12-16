# Teardown Checklist

- Delete test IAM users (`privesc-test-*`, `t1`, etc.)
- Delete access keys before deleting users
- Detach/delete inline and managed policies
- Remove roles from instance profiles before deleting roles
- Delete test Lambda functions
- Terminate EC2 instances and revoke temporary SG rules
- Delete CloudTrail trail / S3 buckets if decommissioning lab
- Confirm AWS Budgets Zero Spend alert remains active
