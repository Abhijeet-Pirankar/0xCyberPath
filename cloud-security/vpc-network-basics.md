# AWS VPC & Network Security Basics

## VPC
- Default VPC CIDR: 172.31.0.0/16
- Default subnets: one per Availability Zone

## Route Tables
- `local` → 172.31.0.0/16
- `0.0.0.0/0` → Internet Gateway (igw) = public subnet

## Security Groups vs NACLs
- Security Group: stateful, instance-level, allow rules only
- Network ACL: stateless, subnet-level, allow + deny rules

## Security lessons
- Public subnet = route to IGW; Private subnet = no IGW route (use for DBs)
- Opening SSH 22 to 0.0.0.0/0 exposes instances to the internet (proved with Nmap in EC2 lab)
- Best practice: restrict SSH to My IP, use bastion/SSM Session Manager, keep DBs private
