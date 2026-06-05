import socket
import sys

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
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5)
        sock.connect((HOST, PORT))

        request = (
            "GET /html HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9) AppleWebKit/537.75.14 (KHTML, like Gecko) Version/7.0.3 Safari/7046A194A\r\n"
            "Accept: text/html\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        sock.sendall(request.encode())

        response = recv_all(sock)

    header, _, body = response.partition(b"\r\n\r\n")
    with open("lab9zad1.html", "wb") as f:
        f.write(body)
    print("Zapisano lab9zad1.html")

    return 0


if __name__ == "__main__":
    sys.exit(run_client())