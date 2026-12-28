# HTTP Request & Response

## HTTP Request
Example:
<br>
GET /filter?category=Gifts HTTP/2<br>
Host: example.com<br>
Cookie: TrackingId=abc123; session=xyz<br>
User-Agent: Mozilla/5.0<br>
Accept: text/html

Parts:
- Method: GET (fetch data), POST (submit data)
- Path: /filter, /login, /api/user
- Query params: ?category=Gifts, ?id=1
- Headers: Host, Cookie, User-Agent, Content-Type
- Body (POST only): username=admin&password=test

## HTTP Response
Example:
<br>
HTTP/2 200 OK<br>
Content-Type: text/html; charset=utf-8<br>
Set-Cookie: session=abc123; Secure; HttpOnly<br>
Content-Length: 4192

Parts:
- Status code: 200 OK, 302 Found, 400 Bad Request, 403 Forbidden, 500 Server Error
- Headers: Content-Type, Set-Cookie, X-Frame-Options
- Body: HTML, JSON, error message

## Status Codes Seen in Labs
- 200 OK: normal response
- 301/302: redirect (login required or folder redirect)
- 400 Bad Request: invalid/missing CSRF token
- 403 Forbidden: no permission
- 500 Server Error: SQL query broke, often an injection clue

## Why It Matters
- SQLi: inject into query params (?category=...) or cookies (TrackingId=...)
- Login bypass: change POST body (username=administrator'--)
- Blind SQLi: read response body for "Welcome back!" (TRUE) vs missing (FALSE)
- IDOR: change ?id=1 to ?id=2
