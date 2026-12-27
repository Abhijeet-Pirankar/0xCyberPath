# IAM Policy JSON Analysis — AmazonS3ReadOnlyAccess

## What the policy allows
- `s3:Get*` → read/download objects
- `s3:List*` → list buckets/objects
- `s3:Describe*` → describe bucket config
- `Resource: "*"` → applies to ALL S3 resources in the account

## What it does NOT allow
- No `s3:Put*` / `s3:Create*` / `s3:Delete*` → cannot modify or delete
- No `iam:*` → cannot create users/keys
- No `ec2:*` → cannot manage servers

## Evaluation logic
- Default is implicit DENY
- Only explicitly allowed actions succeed
- Explicit DENY in any policy overrides Allow
- Identity-based policy (attached to user/group) grants permissions
- Resource-based policy (e.g., S3 bucket policy) can also grant/deny

## CLI verification
- `aws s3 ls` → allowed (List)
- `aws s3 mb s3://test-cli-denied-bucket-2026` → AccessDenied (Create not allowed)
