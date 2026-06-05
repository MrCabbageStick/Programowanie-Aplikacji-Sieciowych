import socket
import sys

HOST = "127.0.0.1"
PORT = 8080
PATH = "/image.jpg"


def fetch_range(start: int, end: int) -> bytes:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5)
        sock.connect((HOST, PORT))

        request = (
            f"GET {PATH} HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            f"Range: bytes={start}-{end}\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        sock.sendall(request.encode())

        response = b""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            response += chunk

    _, _, body = response.partition(b"\r\n\r\n")
    return body


def get_content_length() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5)
        sock.connect((HOST, PORT))

        request = (
            f"HEAD {PATH} HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        sock.sendall(request.encode())

        response = b""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            response += chunk

    for line in response.decode("utf-8", errors="ignore").splitlines():
        if line.lower().startswith("content-length:"):
            return int(line.split(":")[1].strip())
    return 0


def run_client() -> int:
    size = get_content_length()
    if size == 0:
        print("Nie udało się pobrać Content-Length.")
        return -1

    print(f"Rozmiar pliku: {size} bajtów. Pobieranie w 3 częściach...")

    part = size // 3
    chunk1 = fetch_range(0, part - 1)
    chunk2 = fetch_range(part, part * 2 - 1)
    chunk3 = fetch_range(part * 2, size - 1)

    with open("lab9zad3.jpg", "wb") as f:
        f.write(chunk1 + chunk2 + chunk3)
    print("Zapisano lab9zad3.jpg")

    return 0


if __name__ == "__main__":
    sys.exit(run_client())