import socket
import sys

HOST = "127.0.0.1"
PORT = 143
USER = "wompwomp@localhost.local"
PASSWORD = "wompwomp123"


def imap_recv_until_tag(sock: socket.socket, tag: str) -> str:
    response = b""
    while True:
        response += sock.recv(4096)
        for line in response.decode("utf-8", errors="ignore").splitlines():
            if line.startswith(tag):
                return response.decode("utf-8", errors="ignore")


def imap_send(sock: socket.socket, tag: str, command: str) -> str:
    sock.sendall(f"{tag} {command}\r\n".encode())
    return imap_recv_until_tag(sock, tag)


def run_client() -> int:
    msg_id = input("Podaj numer wiadomości do usunięcia: ").strip()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(10)
        sock.connect((HOST, PORT))
        sock.recv(4096)

        imap_send(sock, "A1", f"LOGIN {USER} {PASSWORD}")
        imap_send(sock, "A2", "SELECT Inbox")

        imap_send(sock, "A3", f"STORE {msg_id} +FLAGS (\\Deleted)")
        print(f"Wiadomość {msg_id} oznaczona jako usunięta.")

        imap_send(sock, "A4", "EXPUNGE")
        print(f"Wiadomość {msg_id} fizycznie usunięta.")

        imap_send(sock, "A5", "LOGOUT")

    return 0


if __name__ == "__main__":
    sys.exit(run_client())
