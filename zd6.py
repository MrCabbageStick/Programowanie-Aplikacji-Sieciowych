import base64
import socket
import sys

HOST = "interia.pl"
PORT = 587


def smtp_send(sock: socket.socket, data: bytes) -> str:
    sock.sendall(data)
    return sock.recv(4096).decode("utf-8").strip()


def run_client() -> int:
    sender = input("Nadawca: ").strip()
    password = input("Hasło: ").strip()
    recipient = input("Odbiorca: ").strip()
    subject = input("Temat: ").strip()
    body = input("Treść: ").strip()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(10)
        sock.connect((HOST, PORT))
        sock.recv(1024)

        print(smtp_send(sock, b"EHLO localhost\r\n"))
        print(smtp_send(sock, b"AUTH LOGIN\r\n"))
        print(smtp_send(sock, base64.b64encode(sender.encode()) + b"\r\n"))
        print(smtp_send(sock, base64.b64encode(password.encode()) + b"\r\n"))
        print(smtp_send(sock, f"MAIL FROM: <{sender}>\r\n".encode()))
        print(smtp_send(sock, f"RCPT TO: <{recipient}>\r\n".encode()))
        print(smtp_send(sock, b"DATA\r\n"))

        email = (
            f"From: {sender}\r\n"
            f"To: {recipient}\r\n"
            f"Subject: {subject}\r\n"
            f"\r\n"
            f"{body}\r\n"
            f".\r\n"
        )
        print(smtp_send(sock, email.encode()))
        print(smtp_send(sock, b"QUIT\r\n"))

    return 0


if __name__ == "__main__":
    sys.exit(run_client())
