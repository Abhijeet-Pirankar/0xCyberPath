# PortSwigger SQLi Lab 04 — UNION Attack (Find Text Column)

- **Lab:** SQL injection UNION attack, finding a column containing text
- **Prerequisite:** Query returns 3 columns (from Lab 03).
- **Goal:** Identify which column accepts string data.
- **Method:** Replace NULL with `'a'` one column at a time:
  - `'+UNION+SELECT+'a',NULL,NULL--` → error (col 1 not text)
  - `'+UNION+SELECT+NULL,'a',NULL--` → success (col 2 accepts text)
- **Result:** Column 2 is text-compatible.
- **Why it works:** UNION requires compatible data types; NULL is universal, but `'a'` only works in text columns.
- **Next step:** Use the text column to extract data (e.g., database version, usernames).
- **Fix:** Parameterized queries / prepared statements.
