# CloudTrail Detection Queries

- IAM (global) -> `us-east-1` prefix
- Lambda/EC2 -> `ap-south-1` prefix
- Lambda Invoke data events: `eventCategory: "Data"`, `managementEvent: false`

## Sample Athena SQL

```sql
-- #1
SELECT eventtime, useridentity.arn, eventname, requestparameters
FROM cloudtrail_logs
WHERE eventname = 'CreatePolicyVersion'
  AND json_extract_scalar(requestparameters, '$.setAsDefault') = 'true';

-- #2
SELECT eventtime, useridentity.arn, requestparameters
FROM cloudtrail_logs
WHERE eventname = 'SetDefaultPolicyVersion';

-- #3
SELECT eventtime, useridentity.arn, requestparameters
FROM cloudtrail_logs
WHERE eventname = 'AttachUserPolicy'
  AND requestparameters LIKE '%AdministratorAccess%';

-- #4
SELECT eventtime, useridentity.arn, requestparameters
FROM cloudtrail_logs
WHERE eventname = 'PutUserPolicy'
  AND requestparameters LIKE '%"Action":"*"%';

-- #5
SELECT eventtime, useridentity.arn, requestparameters
FROM cloudtrail_logs
WHERE eventname = 'CreateAccessKey'
  AND json_extract_scalar(requestparameters, '$.userName') != split_part(useridentity.arn, '/', 2);

-- #6
SELECT eventtime, eventcategory, eventname, useridentity.arn, requestparameters
FROM cloudtrail_logs
WHERE eventname IN ('PassRole','CreateFunction','Invoke');

-- #7
SELECT eventtime, useridentity.arn, requestparameters
FROM cloudtrail_logs
WHERE eventname = 'RunInstances'
  AND requestparameters LIKE '%ec2-admin-profile%';

-- #8
SELECT eventtime, useridentity.arn, requestparameters
FROM cloudtrail_logs
WHERE eventname = 'UpdateAssumeRolePolicy';
```
