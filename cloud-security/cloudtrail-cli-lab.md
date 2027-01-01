# AWS CloudTrail CLI Filtering Lab

## Commands used
- `aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=CreateBucket --region ap-southeast-2`

## Result
- Error: AccessDeniedException
- User: arn:aws:iam::078852545928:user/test-readonly
- Message: not authorized to perform cloudtrail:LookupEvents because no identity-based policy allows the action

## Why this happened
- `test-readonly` only has `AmazonS3ReadOnlyAccess`
- `cloudtrail:LookupEvents` is not allowed by that policy
- This proves least privilege is working: read-only S3 user cannot query CloudTrail

## Key concepts
- `aws cloudtrail lookup-events` filters CloudTrail event history via CLI
- AttributeKey can be: EventName, Username, ResourceName, EventSource
- CloudTrail Event history is visible in the AWS Console (as done earlier), but CLI access requires explicit IAM permission
- For SOC/blue team, grant only the minimum CloudTrail permissions needed (e.g., `cloudtrail:LookupEvents`) to the specific role

## Fix / lesson
- If a SOC analyst needs CLI access, attach a scoped policy allowing `cloudtrail:LookupEvents`
- Do not give broad admin permissions to a read-only lab user
