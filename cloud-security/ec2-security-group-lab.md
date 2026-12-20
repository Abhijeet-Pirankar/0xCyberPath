# EC2 + Security Group Lab

- Instance: t3.micro Ubuntu (`i-0c250f532d9de2ac7`), public IP `13.54.69.128`
- Security Group: initially opened SSH (22) + HTTP (80) to `0.0.0.0/0`
- Nmap from Kali confirmed exposed ports
- Remediation: deleted HTTP rule, restricted SSH (22) to My IP only, saved rules
- Rescanned → port 80 filtered
- Terminated instance to avoid billing
