# TryHackMe — Pickle Rick Writeup

## Recon
- Nmap scan found SSH (22) and HTTP (80) open
- Page source (`Ctrl+U`) revealed username: `R1ckRul3s`
- `robots.txt` revealed password: `Wubbalubbadubdub`

## Access
- Gobuster found `/login.php` and `/portal.php`
- Logged in with `R1ckRul3s` / `Wubbalubbadubdub`
- Portal gave command execution as `www-data`

## Ingredients
1. `less Sup3rS3cretPickl3Ingred.txt` → `mr. meeseek hair`
2. `less "/home/rick/second ingredients"` → `1 jerry tear`
3. `sudo -l` showed `(ALL) NOPASSWD: ALL` → `sudo less /root/3rd.txt` → `fleeb juice`

## Key lessons
- Always check page source and robots.txt
- Gobuster discovers hidden login panels
- `sudo -l` is a critical privilege escalation check
