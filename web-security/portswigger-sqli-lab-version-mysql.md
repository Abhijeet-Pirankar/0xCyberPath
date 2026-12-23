# PortSwigger SQLi Lab — Querying Database Version (MySQL/Microsoft)

- **Lab:** SQL injection attack, querying the database type and version on MySQL and Microsoft
- **Columns:** 2 columns, both text-compatible
- **Payload used:** `'+UNION+SELECT+@@version,NULL#`
- **Result:** Retrieved database version string `8.0.42-0ubuntu0.20.04.1`
- **Why `#` works:** MySQL comment syntax (unlike `--` which needs a trailing space)
- **Why `@@version` works:** Global variable supported by both MySQL and Microsoft SQL Server
- **Fix:** Parameterized queries / prepared statements
