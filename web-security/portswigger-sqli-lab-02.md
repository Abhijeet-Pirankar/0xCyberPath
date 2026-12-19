# PortSwigger SQLi Lab 02 — Login Bypass

- **Lab:** SQL injection vulnerability allowing login bypass
- **Payload:** `administrator'--` in the `username` field (password: anything)
- **Why it works:** Closes the username string early and uses `--` to comment out the password check in the SQL query.
- **Result:** Logged in as `administrator` without a valid password (`/my-account?id=administrator`).
- **Fix:** Use parameterized queries / prepared statements.
- **Tool learned:** Burp Suite Repeater + handling CSRF/session cookies properly.
