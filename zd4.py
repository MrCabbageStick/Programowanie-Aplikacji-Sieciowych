import socket
import sys
import urllib.parse

HOST = "127.0.0.1"
PORT = 8080


def recv_all(sock: socket.socket) -> bytes:
    response = b""
    while True:
        chunk = sock.recv(4096)
        if not chunk:
            break
        response += chunk
    return response


def run_client() -> int:
    name = input("Imię: ").strip()
    email = input("Email: ").strip()

    body = urllib.parse.urlencode({"name": name, "email": email})

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5)
        sock.connect((HOST, PORT))

        request = (
            "POST /post HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            "Content-Type: application/x-www-form-urlencoded\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
            f"{body}"
        )
        sock.sendall(request.encode())

        response = recv_all(sock)

    print(response.decode("utf-8", errors="ignore"))

    return 0


if __name__ == "__main__":
    sys.exit(run_client())