# #6 PassRole + Lambda CreateFunction + Invoke

## Vulnerability
`iam:PassRole` to Lambda + `lambda:CreateFunction`/`InvokeFunction` lets attacker execute code as admin role.

## Setup
- Role: `lambda-admin-role` (trusted by `lambda.amazonaws.com`, AdministratorAccess)
- Attacker: `privesc-test-06` (`PassRole` + Lambda create/invoke)
- Function: `privesc-test-06-func`, handler calls `iam.list_users()`.

## Exploit
- Create function with admin role, invoke it.

## Verification
- `output.json` body lists users including `cli-admin`.

## Logging
- `AssumeRole` (mgmt) + `Invoke` (Data event: `managementEvent: false`, `eventCategory: Data`) in `ap-south-1` batch `20261215T0445Z`.
