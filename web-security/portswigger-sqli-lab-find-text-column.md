# PortSwigger SQLi Lab — Finding a Column Containing Text

- **Lab:** SQL injection UNION attack, finding a column containing text
- **Column count:** 3 columns
- **Text-compatible column:** Column 2 (or whichever accepted `PTQBiD`)
- **Payload:** `'+UNION+SELECT+NULL,'PTQBiD',NULL--`
- **Response proof:** `<th>PTQBiD</th>` appeared in the HTML table
- **Why it works:** The original query returns 3 columns; only the text-compatible column accepts a string. Replacing NULL with the lab's random string confirms which column renders text.
- **Fix:** Parameterized queries / prepared statements.
  
