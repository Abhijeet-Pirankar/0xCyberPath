# S3 Public Bucket Lab — Misconfiguration & Remediation

## Bucket
- Name: `public-lab-abhijeet-2026`
- Region: ap-southeast-2 (Sydney)

## What I did
1. Created S3 bucket with Block Public Access disabled
2. Added public bucket policy allowing `s3:GetObject` to `Principal: *`
3. Uploaded `couse section.pdf`
4. Opened Object URL in Incognito → PDF was accessible without authentication (public exposure confirmed)

## Risk
- Anyone on the internet can read objects in the bucket
- Public S3 buckets are one of the most common causes of cloud data leaks

## Remediation
- Re-enabled Block all public access
- Deleted the public bucket policy
- Object URL now returns `AccessDenied`

## Lesson
- S3 is private by default — exposure happens through explicit misconfiguration
- Always verify bucket policy + Block Public Access before uploading sensitive data
