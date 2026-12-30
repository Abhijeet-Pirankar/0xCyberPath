# TryHackMe — Introduction to SIEM Writeup

## What is SIEM?
Security Information and Event Management — collects logs from across the network,
stores them centrally, correlates events, and raises alerts.

## Log Sources
- Host-centric: Windows Event logs, Sysmon, registry changes, process execution
- Network-centric: SSH, VPN, HTTP/S, FTP, firewall logs

## Log Ingestion Methods
- Agent/Forwarder: lightweight tool installed on endpoint
- Syslog: protocol to send real-time data to central destination
- Manual Upload: ingest offline data (Splunk, ELK)
- Port-Forwarding: SIEM listens on a port, endpoints forward data

## Key Answers
- SIEM = Security Information and Event Management System
- Registry activity = host-centric
- VPN activity = network-centric
- Linux HTTP logs = /var/log/httpd
- Event ID for cleared logs = 104
- Alert requiring tuning = False Positive
- Suspicious process = cudominer.exe
- User = chris
- Hostname = HR_02
- Rule term matched = miner
- Event classification = True Positive
- Flag = THM{000_SIEM_INTRO}

## Lesson
SIEM centralizes logs and correlates events. Alert triage requires understanding
the rule, the log source, and whether the alert is a true or false positive.
