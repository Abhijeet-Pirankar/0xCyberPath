# AWS Detection Lab — CloudTrail Event History

## What I did
- Opened CloudTrail → Event history (Asia Pacific / Sydney)
- Saw 50+ management events from the last 90 days
- Reviewed key events:
  - `TerminateInstances` — confirmed EC2 lab cleanup (instance `i-0c250f532d9de2ac7`)
  - `RevokeSecurityGroupIngress` — Security Group lockdown
  - `DeleteNetworkInterface` — termination cleanup
  - `UpdateInstanceInformation` — EC2/SSM heartbeat

## Event details checked
- Event time, user name, event source, resource type/name, request parameters

## Key concepts
- CloudTrail logs AWS API activity ("who did what, when")
- Event history = free, 90-day management events, enabled by default
- GuardDuty = managed threat detection analyzing CloudTrail/VPC/DNS logs
- GuardDuty is blocked in the New Project Free Plan sandbox (requires Paid Plan / advanced features)
