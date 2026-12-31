# AWS CloudWatch Logs Insights — Basics

- Opened CloudWatch → Logs Insights / Log Analytics
- Learned query syntax:
  fields @timestamp, @message
  | filter @message like /ERROR/
  | sort @timestamp desc
  | limit 20
- Checked Log groups: none available in current Free Plan lab account
- Key concepts:
  - CloudWatch Logs stores logs from services (Lambda, VPC Flow Logs, CloudTrail trail, EC2)
  - Logs Insights queries log data using a SQL-like query language
  - Metric filters can turn log patterns into alarms (e.g., count "ERROR" > 5)
  - CloudTrail Event history (which I used earlier) is separate from CloudWatch Logs unless a trail is configured to send to CloudWatch Logs
- Limitation: no log groups present in this sandbox account, so no live query results
