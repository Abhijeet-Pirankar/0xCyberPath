# PortSwigger Access Control Lab 03 — User Role Controlled by Request Parameter

- **Lab:** User role controlled by request parameter
- **Vulnerability:** Application trusts client-side cookie `Admin=false` for authorization
- **Discovery:** Logged in as `wiener`, inspected request in Burp, saw `Cookie: Admin=false; session=...`
- **Exploit:**
  - Changed cookie to `Admin=true`
  - Accessed `/admin` → admin panel loaded
  - Called `/admin/delete?username=carlos` → 302 Found
- **Impact:** Vertical privilege escalation (normal user → admin) via cookie tampering
- **Fix:** Enforce server-side authorization; never trust client-controlled cookies/parameters for role decisions
