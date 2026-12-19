# PortSwigger SQLi Lab 01 — Retrieval of Hidden Data

- **Lab:** SQL injection vulnerability in WHERE clause allowing retrieval of hidden data
- **Vulnerable parameter:** `category` in `/filter?category=...`
- **Payload:** `'+OR+1=1--`
- **Why it works:** Closes the category string, makes the condition always true (`OR 1=1`), and comments out the `AND released = 1` restriction.
- **Fix:** Use parameterized queries / prepared statements.
- **Tool used:** Burp Suite Community Edition (Proxy → HTTP history → Repeater)
