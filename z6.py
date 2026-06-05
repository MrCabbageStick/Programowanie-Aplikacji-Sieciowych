import os
import socket
import sys
from email.utils import formatdate

HOST = "127.0.0.1"
PORT = 8080
PATH = "/image.jpg"
OUTPUT_FILE = "lab9zad6.jpg"


def fetch_range(start: int, end: int, last_modified: str | None) -> tuple[int, bytes]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5)
        sock.connect((HOST, PORT))

        headers = (
            f"GET {PATH} HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            f"Range: bytes={start}-{end}\r\n"
        )
        if last_modified:
            headers += f"If-Modified-Since: {last_modified}\r\n"
        headers += "Connection: close\r\n\r\n"

        sock.sendall(headers.encode())

        response = b""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            response += chunk

    status_line = response.split(b"\r\n", 1)[0].decode()
    status_code = int(status_line.split()[1])
    _, _, body = response.partition(b"\r\n\r\n")
    return status_code, body


def get_file_info() -> tuple[int, str | None]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5)
        sock.connect((HOST, PORT))
        sock.sendall(
            f"HEAD {PATH} HTTP/1.1\r\nHost: {HOST}\r\nConnection: close\r\n\r\n".encode()
        )
        response = b""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            response += chunk

    size = 0
    last_modified = None
    for line in response.decode("utf-8", errors="ignore").splitlines():
        if line.lower().startswith("content-length:"):
            size = int(line.split(":")[1].strip())
        if line.lower().startswith("last-modified:"):
            last_modified = line.split(":", 1)[1].strip()

    return size, last_modified


def run_client() -> int:
    size, last_modified = get_file_info()
    if size == 0:
        print("Nie udało się pobrać informacji o pliku.")
        return -1

    # Use stored modification time if file already exists
    stored_modified: str | None = None
    if os.path.exists(OUTPUT_FILE):
        mtime = os.path.getmtime(OUTPUT_FILE)
        stored_modified = formatdate(mtime, usegmt=True)
        print(f"Plik istnieje. Sprawdzam, czy zmienił się od: {stored_modified}")

    part = size // 3
    ranges = [(0, part - 1), (part, part * 2 - 1), (part * 2, size - 1)]
    chunks: list[bytes] = []
    modified = False

    for start, end in ranges:
        code, body = fetch_range(start, end, stored_modified)
        if code == 304:
            print(f"Część {start}-{end}: 304 Not Modified, pomijam.")
        elif code in (200, 206):
            chunks.append(body)
            modified = True
        else:
            print(f"Nieoczekiwany kod: {code}")
            return -1

    if modified:
        with open(OUTPUT_FILE, "wb") as f:
            f.write(b"".join(chunks))
        print(f"Zapisano {OUTPUT_FILE}")
    else:
        print("Plik nie zmienił się - pobieranie pominięte.")

    return 0


if __name__ == "__main__":
    sys.exit(run_client())