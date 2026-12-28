# HTTP Request & Response

## HTTP Request
Example:
GET /filter?category=Gifts HTTP/2
Host: example.com
Cookie: TrackingId=abc123; session=xyz
User-Agent: Mozilla/5.0
Accept: text/html

Parts:
- Method: GET (fetch data), POST (submit data)
- Path: /filter, /login, /api/user
- Query params: ?category=Gifts, ?id=1
- Headers: Host, Cookie, User-Agent, Content-Type
- Body (POST only): username=admin&password=test

## HTTP Response
Example:
HTTP/2 200 OK
Content-Type: text/html; charset=utf-8
Set-Cookie: session=abc123; Secure; HttpOnly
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
