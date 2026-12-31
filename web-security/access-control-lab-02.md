# PortSwigger Access Control Lab 02 — Unpredictable URL

- **Lab:** Unprotected admin functionality with unpredictable URL
- **Vulnerability:** Admin URL hidden in client-side JavaScript, no server-side auth check
- **Discovery:** Viewed page source (`Ctrl+U`), searched for `admin`, found `href='/admin-xxxxxx'`
- **Exploit:** Navigated directly to the leaked admin URL and deleted `carlos`
- **Impact:** Client-side hiding is not security; anyone can read JS and access the admin panel
- **Fix:** Enforce server-side authentication and authorization; never rely on client-side checks
