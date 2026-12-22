# AWS Detection Lab — CloudTrail & GuardDuty Limitation

## CloudTrail (done earlier)
- Reviewed CloudTrail Event history in Sydney region
- Observed management events: CreateBucket, PutBucketPolicy, DeleteBucketPolicy, PutBucketPublicAccessBlock
- Understood that CloudTrail logs "who did what, when" (audit trail)

## GuardDuty (blocked by Free Plan)
- Attempted to enable GuardDuty via AWS Console
- Account is in "New Project" Free Plan sandbox
- GuardDuty requires Paid Plan / advanced features; red button did not open
- Region is locked to ap-southeast-2 (Sydney); region dropdown is hidden in this mode

## Key concept
- CloudTrail = foundational audit log (management events)
- GuardDuty = managed threat detection that analyzes CloudTrail + VPC Flow Logs + DNS logs
- In a paid/advanced environment, GuardDuty generates findings like Recon:EC2/PortProbeUnprotectedPort
