import os
import socket
import sys

HOST = "127.0.0.1"
PORT = 8080

INDEX_HTML = """<!DOCTYPE html>
<html lang="pl">
<head><meta charset="utf-8"><title>Strona główna</title></head>
<body><h1>Witaj!</h1><p>Lokalny serwer HTTP działa poprawnie.</p></body>
</html>"""

NOT_FOUND_HTML = """<!DOCTYPE html>
<html lang="pl">
<head><meta charset="utf-8"><title>404 Not Found</title></head>
<body><h1>404 - Nie znaleziono</h1><p>Szukany zasób nie istnieje.</p></body>
</html>"""

MIME_TYPES: dict[str, str] = {
    ".html": "text/html; charset=utf-8",
    ".htm":  "text/html; charset=utf-8",
    ".txt":  "text/plain; charset=utf-8",
    ".png":  "image/png",
    ".jpg":  "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif":  "image/gif",
    ".css":  "text/css",
    ".js":   "application/javascript",
}


def build_response(status: int, reason: str, body: bytes, content_type: str) -> bytes:
    headers = (
        f"HTTP/1.1 {status} {reason}\r\n"
        f"Content-Type: {content_type}\r\n"
        f"Content-Length: {len(body)}\r\n"
        f"Connection: close\r\n"
        f"\r\n"
    )
    return headers.encode() + body


def handle_request(raw: bytes) -> bytes:
    try:
        first_line = raw.split(b"\r\n", 1)[0].decode()
        parts = first_line.split()
        if len(parts) < 2:
            return build_response(400, "Bad Request", b"Bad Request", "text/plain")

        method, path = parts[0], parts[1]

        if path == "/" or path == "/index.html":
            body = INDEX_HTML.encode("utf-8")
            return build_response(200, "OK", body, "text/html; charset=utf-8")

        # Try to serve a file from current directory
        file_path = path.lstrip("/")
        if os.path.isfile(file_path):
            ext = os.path.splitext(file_path)[1].lower()
            content_type = MIME_TYPES.get(ext, "application/octet-stream")
            with open(file_path, "rb") as f:
                body = f.read()
            if method == "HEAD":
                headers = (
                    f"HTTP/1.1 200 OK\r\n"
                    f"Content-Type: {content_type}\r\n"
                    f"Content-Length: {len(body)}\r\n"
                    f"Connection: close\r\n\r\n"
                )
                return headers.encode()
            return build_response(200, "OK", body, content_type)

        body = NOT_FOUND_HTML.encode("utf-8")
        return build_response(404, "Not Found", body, "text/html; charset=utf-8")

    except Exception:
        return build_response(500, "Internal Server Error", b"Internal Server Error", "text/plain")


def run_server() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"HTTP server nasłuchuje na http://{HOST}:{PORT}/")

        try:
            while True:
                conn, addr = server.accept()
                with conn:
                    data = conn.recv(4096)
                    if not data:
                        continue
                    first_line = data.split(b"\r\n", 1)[0].decode(errors="ignore")
                    print(f"  {addr[0]} > {first_line}")
                    conn.sendall(handle_request(data))
        except KeyboardInterrupt:
            print("\nZatrzymano.")

    return 0


if __name__ == "__main__":
    sys.exit(run_server())