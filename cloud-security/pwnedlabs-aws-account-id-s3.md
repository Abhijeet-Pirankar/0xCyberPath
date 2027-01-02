# Pwned Labs — Identify AWS Account ID from Public S3 Bucket

- **Lab:** Identify the AWS Account ID from a Public S3 Bucket (Free, Beginner)
- **Target:** `54.204.171.32` (Mega Big Tech website)
- **Tools:** Nmap, AWS CLI, `s3-account-search`

## Steps
1. Nmap found port 80 open (Apache 2.4.52)
2. Visited website → page source revealed S3 bucket name `mega-big-tech`
3. Configured AWS CLI with lab credentials (IAM user `s3user`, account `427648302155`)
4. Note: `aws s3 ls` was denied by `AWSCompromisedKeyQuarantineV3` policy (expected)
5. Assumed role `arn:aws:iam::427648302155:role/LeakyBucket`
6. Ran:
   ```bash
   s3-account-search arn:aws:iam::427648302155:role/LeakyBucket mega-big-tech
