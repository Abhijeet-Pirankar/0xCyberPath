# PortSwigger Access Control Lab 04 — User Role Modified in Profile (Mass Assignment)

- **Lab:** User role can be modified in user profile
- **Vulnerability:** Mass assignment / autobinding — profile update binds all JSON fields to the user model
- **Discovery:** Updated email in Burp Repeater; response returned user object including `"roleid":1`
- **Exploit:** Added `"roleid":2` to the JSON body → response confirmed role changed to 2 → accessed `/admin` and deleted `carlos`
- **Impact:** Vertical privilege escalation (normal user → admin)
- **Fix:** Whitelist allowed fields in profile updates (DTO); never bind role/permission fields from user input
