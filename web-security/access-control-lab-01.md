# PortSwigger Access Control Lab 01 — Unprotected Admin Functionality

- **Lab:** Unprotected admin functionality
- **Discovery:** Checked `/robots.txt` → found `Disallow: /administrator-panel`
- **Exploit:** Navigated directly to `/administrator-panel` in browser
- **Result:** Admin panel loaded without authentication; deleted user `carlos` → Solved
- **Why it works:** Admin panel path is hidden but not protected by authentication or authorization checks
- **Fix:** Enforce proper authentication + role-based access control on all admin routes; don't rely on path obscurity
