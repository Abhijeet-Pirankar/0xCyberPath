# AWS CLI Lab — Least Privilege Test with test-readonly

- Installed AWS CLI v2 (`aws-cli/2.38.1`) in Kali Linux
- Configured with `test-readonly` IAM credentials (`ap-southeast-2`)
- `aws sts get-caller-identity` → confirmed identity
- `aws s3 ls` → allowed (read/list)
- `aws s3 mb s3://test-cli-denied-bucket-2026` → AccessDenied (least privilege working)
