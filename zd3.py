import re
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

        list_resp = imap_send(sock, "A2", 'LIST "" "*"')
        mailboxes = []
        for line in list_resp.splitlines():
            if line.startswith("* LIST"):
                mailboxes.append(line.split()[-1].strip('"'))

        total = 0
        for i, mbx in enumerate(mailboxes, start=3):
            tag = f"A{i}"
            resp = imap_send(sock, tag, f'STATUS "{mbx}" (MESSAGES)')
            match = re.search(r"MESSAGES (\d+)", resp)
            if match:
                count = int(match.group(1))
                print(f"{mbx}: {count}")
                total += count

        print(f"\nŁącznie: {total} wiadomości")
        imap_send(sock, f"A{len(mailboxes) + 3}", "LOGOUT")

    return 0


if __name__ == "__main__":
    sys.exit(run_client())
