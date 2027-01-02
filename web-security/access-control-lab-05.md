# PortSwigger Access Control Lab 05 — URL-Based Access Control Bypass

- **Lab:** URL-based access control can be circumvented
- **Vulnerability:** Front-end blocks `/admin` by request line path, but back-end routes based on `X-Original-URL` header
- **Discovery:** `/admin` in browser → "Access denied" (front-end). Sent `GET /` with `X-Original-URL: /invalid` → 404 (back-end processes header)
- **Exploit:**
  - `GET /` + `X-Original-URL: /admin` → 302 to `/admin`
  - `GET /?username=carlos` + `X-Original-URL: /admin/delete` → carlos deleted
- **Note:** HTTP/2 lowercases header names; downgrade to HTTP/1.1 if needed
- **Fix:** Enforce authorization at the back-end on every request; never trust client-supplied routing headers like `X-Original-URL` without verifying they came from a trusted proxy
