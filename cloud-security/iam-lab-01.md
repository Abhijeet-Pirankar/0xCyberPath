# IAM Lab 01 — Create Read-Only User

- Created IAM user: `test-readonly`
- Console access: Disabled
- Attached managed policy: `AmazonS3ReadOnlyAccess`

## Key concepts
- IAM = Identity and Access Management (global service, not region-bound)
- Default is implicit DENY; access must be explicitly allowed by policy
- Least privilege: grant only the permissions needed for the task
- `AmazonS3ReadOnlyAccess` allows listing/reading S3 resources, not modifying/deleting them

## Mapping from Linux
- Linux users/groups + `chmod` → IAM users/roles + IAM policies
- `sudo` → role assumption / elevated policy permissions

# IAM Lab 01 — Read-Only User

- Created IAM user: `test-readonly`
- Console access: Disabled (programmatic only)
- Attached managed policy: `AmazonS3ReadOnlyAccess`

## Policy summary
- Allows: `s3:Get*`, `s3:List*`
- Denies: creating, modifying, or deleting S3 resources (implicit deny)

## Key concepts
- IAM = global service (not region-bound)
- Default is implicit DENY; permissions must be explicitly allowed
- Least privilege = only the minimum permissions needed
- Mapping: Linux chmod/users → IAM users/policies

## Verification
- User appears in IAM users list with policy attached
