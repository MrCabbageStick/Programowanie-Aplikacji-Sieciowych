import socket
import sys

HOST = "127.0.0.1"
PORT = 2525


def handle_client(conn: socket.socket) -> None:
    with conn:
        conn.sendall(b"220 mock.local ESMTP ready\r\n")
        in_data = False

        while True:
            data = conn.recv(4096)
            if not data:
                break

            message = data.decode("utf-8", errors="ignore").strip()
            print(f"  < {message}")
            cmd = message.upper()

            if in_data:
                if message.strip() == ".":
                    conn.sendall(b"250 OK: message accepted\r\n")
                    in_data = False
                continue

            if cmd.startswith(("HELO", "EHLO")):
                conn.sendall(b"250 mock.local\r\n")
            elif cmd == "AUTH LOGIN":
                conn.sendall(b"334 VXNlcm5hbWU6\r\n")
            elif cmd.startswith("MAIL FROM"):
                conn.sendall(b"250 OK\r\n")
            elif cmd.startswith("RCPT TO"):
                conn.sendall(b"250 OK\r\n")
            elif cmd == "DATA":
                conn.sendall(b"354 End data with <CR><LF>.<CR><LF>\r\n")
                in_data = True
            elif cmd == "QUIT":
                conn.sendall(b"221 Bye\r\n")
                break
            elif cmd == "RSET":
                conn.sendall(b"250 OK\r\n")
            elif cmd == "NOOP":
                conn.sendall(b"250 OK\r\n")
            else:
                # Second recv for AUTH username/password lines
                conn.sendall(b"334 UGFzc3dvcmQ6\r\n")


def run_server() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"Mock SMTP server nasłuchuje na {HOST}:{PORT}")

        try:
            while True:
                conn, addr = server.accept()
                print(f"\nPołączenie od {addr}")
                handle_client(conn)
        except KeyboardInterrupt:
            print("\nZatrzymano.")

    return 0


if __name__ == "__main__":
    sys.exit(run_server())
