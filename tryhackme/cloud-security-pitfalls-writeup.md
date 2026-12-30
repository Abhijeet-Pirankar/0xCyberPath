# TryHackMe — Cloud Security Pitfalls Writeup

## Cloud Models
- IaaS: you manage VMs/networks
- PaaS: provider manages platform, you manage code
- SaaS: provider manages everything

## Shared Responsibility
- Provider secures OF the cloud (infrastructure)
- You secure IN the cloud (data, IAM, configuration)
- Accountability ≠ risk transfer (supply chain risk remains)

## Logging Challenges
- Paid Logs
- Poor Format
- Lack of Integration

## What to Monitor
- Workloads (VMs, containers)
- Cloud Services (databases, storage)
- Control Plane (admin logins/actions)

## Tools
- CSPM: misconfiguration/posture management
- CWPP: workload protection (Falco, Tetragon)
- CASB: access/policy enforcement

## Challenge Flags
- THM{flag_as_a_service!}
- THM{ready_for_cloud_migration!}

## Lesson
Moving to cloud doesn't automatically make you secure. You need cloud-specific practices around logging, IAM, and monitoring.
