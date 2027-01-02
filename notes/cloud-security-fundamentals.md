# Cloud Security Fundamentals

## 1. Shared Responsibility Model

- **Provider is responsible for security OF the cloud**
  - Physical data centers, hardware, networking, hypervisor
  - Managed service infrastructure
- **Customer is responsible for security IN the cloud**
  - IAM users/roles/policies
  - S3 bucket permissions
  - Security groups / firewall rules
  - Data encryption and access
  - Logging and monitoring (CloudTrail, CloudWatch)

### Key point
"Provider responsible" does NOT mean "risk transfer". If the provider's control plane
is compromised, the blast radius can land in your account. You still need detection
and least privilege.

## 2. AWS IAM Policy Evaluation Logic

When a request is made, AWS evaluates policies in this order:

1. **Explicit Deny** → always wins. If any policy explicitly denies, access is denied.
2. **Service Control Policies (SCPs)** / Organization boundaries → can block access.
3. **Resource-based policies** (e.g., S3 bucket policy) → can grant access directly.
4. **Identity-based policies** (attached to user/group/role) → grant permissions.
5. **Permissions boundaries** → limit maximum permissions.
6. **Session policies** → further restrict temporary credentials.

### Default behavior
- **Implicit deny**: if nothing allows the action, it is denied.
- **Explicit allow**: must be present in at least one applicable policy.
- **Explicit deny**: overrides any allow.

### Simple mental model
```text
Request → Explicit Deny? → DENY
        → Allowed by identity/resource/session? → ALLOW
        → Otherwise → DENY (implicit)
