# HTTP Request & Response

## HTTP Request
What the browser sends to the server.

```http
GET /filter?category=Gifts HTTP/2
Host: example.com
Cookie: TrackingId=abc123; session=xyz
User-Agent: Mozilla/5.0
Accept: text/html

Parts:

    Method: GET (fetch), POST (submit data)

    Path: /filter, /login

    Query params: ?category=Gifts, ?id=1

    Headers: Host, Cookie, User-Agent, Content-Type

    Body (POST only): username=admin&password=test


    HTTP Response

What the server sends back.
http

HTTP/2 200 OK
Content-Type: text/html; charset=utf-8
Set-Cookie: session=abc123; Secure; HttpOnly
Content-Length: 4192

<!DOCTYPE html>...

Parts:

    Status code: 200 OK, 302 Found, 400 Bad Request, 403 Forbidden, 500 Server Error

    Headers: Content-Type, Set-Cookie, X-Frame-Options

    Body: HTML, JSON, error message
