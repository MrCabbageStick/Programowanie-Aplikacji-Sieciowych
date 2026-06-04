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
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(10)
        sock.connect((HOST, PORT))
        sock.recv(4096)

        imap_send(sock, "A1", f"LOGIN {USER} {PASSWORD}")
        imap_send(sock, "A2", "SELECT Inbox")

        search_resp = imap_send(sock, "A3", "SEARCH NEW")
        msg_ids: list[str] = []
        for line in search_resp.splitlines():
            if line.startswith("* SEARCH"):
                msg_ids = line.split()[2:]
                break

        if not msg_ids:
            print("Brak nowych wiadomości.")
            imap_send(sock, "A4", "LOGOUT")
            return 0

        tag_counter = 4
        for msg_id in msg_ids:
            fetch_tag = f"A{tag_counter}"
            fetch_resp = imap_send(sock, fetch_tag, f"FETCH {msg_id} BODY[]")
            print(f"--- Wiadomość {msg_id} ---")
            print(fetch_resp)
            tag_counter += 1

            store_tag = f"A{tag_counter}"
            imap_send(sock, store_tag, f"STORE {msg_id} +FLAGS (\\Seen)")
            print(f"Wiadomość {msg_id} oznaczona jako przeczytana.")
            tag_counter += 1

        imap_send(sock, f"A{tag_counter}", "LOGOUT")

    return 0


if __name__ == "__main__":
    sys.exit(run_client())
