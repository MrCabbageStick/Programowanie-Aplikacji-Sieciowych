import base64
import os
import socket
import sys

HOST = "interia.pl"
PORT = 587
BOUNDARY = "----_NextPart_Lab6_Zad8"

MIME_TYPES: dict[str, str] = {
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "gif": "image/gif",
    "bmp": "image/bmp",
}


def smtp_send(sock: socket.socket, data: bytes) -> str:
    sock.sendall(data)
    return sock.recv(4096).decode("utf-8").strip()


def run_client() -> int:
    sender = input("Nadawca: ").strip()
    password = input("Hasło: ").strip()
    recipient = input("Odbiorca: ").strip()
    subject = input("Temat: ").strip()
    body = input("Treść: ").strip()
    filepath = input("Ścieżka do obrazka: ").strip()

    if not os.path.exists(filepath):
        print(f"Plik nie istnieje: {filepath}")
        return -1

    filename = os.path.basename(filepath)
    ext = filename.rsplit(".", 1)[-1].lower()
    mime_type = MIME_TYPES.get(ext, "application/octet-stream")

    with open(filepath, "rb") as f:
        b64_content = base64.b64encode(f.read()).decode("utf-8")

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

        b64_lines = "\r\n".join(b64_content[i:i+76] for i in range(0, len(b64_content), 76))

        email = (
            f"From: {sender}\r\n"
            f"To: {recipient}\r\n"
            f"Subject: {subject}\r\n"
            f"MIME-Version: 1.0\r\n"
            f"Content-Type: multipart/mixed; boundary=\"{BOUNDARY}\"\r\n"
            f"\r\n"
            f"--{BOUNDARY}\r\n"
            f"Content-Type: text/plain; charset=utf-8\r\n"
            f"\r\n"
            f"{body}\r\n"
            f"--{BOUNDARY}\r\n"
            f"Content-Type: {mime_type}; name=\"{filename}\"\r\n"
            f"Content-Transfer-Encoding: base64\r\n"
            f"Content-Disposition: attachment; filename=\"{filename}\"\r\n"
            f"\r\n"
            f"{b64_lines}\r\n"
            f"--{BOUNDARY}--\r\n"
            f".\r\n"
        )
        print(smtp_send(sock, email.encode("utf-8")))
        print(smtp_send(sock, b"QUIT\r\n"))

    return 0


if __name__ == "__main__":
    sys.exit(run_client())
