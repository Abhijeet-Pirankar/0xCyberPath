# TryHackMe — OhSINT Writeup

## Tools used
- `exiftool` — read image metadata
- Google / GitHub / X (Twitter) — username pivoting
- WiGLE — BSSID/WiFi geolocation

## Recon chain
1. Downloaded `WindowsXP.jpg` and ran `exiftool` → found Copyright/Artist: `OWoodflint`
2. Pivoted username `OWoodflint` across platforms:
   - GitHub: found repo with leaked password
   - X/Twitter: avatar revealed cat; profile/banner hinted location
   - WordPress blog: revealed city and holiday destination
3. Used WiGLE with the BSSID to find the WiFi SSID

## Key answers
- Avatar: `cat`
- City: `London`
- Personal email: found on GitHub
- Holiday destination: found on WordPress
- Password: found in GitHub repo
- WiFi SSID: found via WiGLE

## Lesson
OSINT/recon is the first phase of any attack. Metadata, username reuse, and public profiles can leak location, email, and credentials—useful for both red team recon and blue team awareness.
