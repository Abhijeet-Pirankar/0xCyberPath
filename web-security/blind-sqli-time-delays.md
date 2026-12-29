# PortSwigger Blind SQLi Lab — Time Delays

- **Lab:** Blind SQL injection with time delays
- **Injection point:** `TrackingId` cookie
- **Payload:** `'||pg_sleep(10)--` (PostgreSQL)
- **Signal:** Response takes ~10 seconds longer when payload executes
- **Why it works:** `pg_sleep()` pauses the database; `||` concatenates into the SQL expression; `--` comments out the rest
- **Fix:** Parameterized queries / prepared statements
