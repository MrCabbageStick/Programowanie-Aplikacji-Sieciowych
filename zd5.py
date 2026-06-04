import socket
import sys

HOST = "127.0.0.1"
PORT = 143

MOCK_MESSAGES = {
    "1": ("From: sender@example.com\r\nSubject: Test 1\r\n\r\nTreść wiadomości pierwszej.", ["\\Recent"]),
    "2": ("From: sender@example.com\r\nSubject: Test 2\r\n\r\nTreść wiadomości drugiej.", ["\\Seen"]),
}


def handle_client(conn: socket.socket) -> None:
    with conn:
        conn.sendall(b"* OK Mock IMAP Server ready\r\n")

        while True:
            data = conn.recv(4096)
            if not data:
                break

            message = data.decode("utf-8", errors="ignore").strip()
            print(f"  < {message}")

            parts = message.split(None, 2)
            if len(parts) < 2:
                continue

            tag = parts[0]
            cmd = parts[1].upper()
            args = parts[2] if len(parts) > 2 else ""

            if cmd == "LOGIN":
                conn.sendall(f"{tag} OK Logged in\r\n".encode())

            elif cmd == "LOGOUT":
                conn.sendall(b"* BYE Logging out\r\n")
                conn.sendall(f"{tag} OK Logout completed\r\n".encode())
                break

            elif cmd == "LIST":
                conn.sendall(b'* LIST (\\HasNoChildren) "/" Inbox\r\n')
                conn.sendall(b'* LIST (\\HasNoChildren) "/" Sent\r\n')
                conn.sendall(b'* LIST (\\HasNoChildren) "/" Trash\r\n')
                conn.sendall(f"{tag} OK List completed\r\n".encode())

            elif cmd == "SELECT":
                conn.sendall(b"* FLAGS (\\Answered \\Flagged \\Deleted \\Seen \\Draft)\r\n")
                conn.sendall(f"* {len(MOCK_MESSAGES)} EXISTS\r\n".encode())
                conn.sendall(b"* 1 RECENT\r\n")
                conn.sendall(f"{tag} OK [READ-WRITE] Select completed\r\n".encode())

            elif cmd == "STATUS":
                mbx = args.split()[0].strip('"')
                messages = len(MOCK_MESSAGES) if mbx.lower() == "inbox" else 0
                conn.sendall(f'* STATUS "{mbx}" (MESSAGES {messages})\r\n'.encode())
                conn.sendall(f"{tag} OK Status completed\r\n".encode())

            elif cmd == "SEARCH":
                criterion = args.strip().upper()
                if criterion == "NEW":
                    new_ids = [mid for mid, (_, flags) in MOCK_MESSAGES.items() if "\\Recent" in flags]
                    ids_str = " ".join(new_ids)
                else:
                    ids_str = " ".join(MOCK_MESSAGES.keys())
                conn.sendall(f"* SEARCH {ids_str}\r\n".encode())
                conn.sendall(f"{tag} OK Search completed\r\n".encode())

            elif cmd == "FETCH":
                msg_id = args.split()[0]
                if msg_id in MOCK_MESSAGES:
                    body, flags = MOCK_MESSAGES[msg_id]
                    conn.sendall(f"* {msg_id} FETCH (BODY[] {{{len(body)}}}\r\n{body})\r\n".encode())
                conn.sendall(f"{tag} OK Fetch completed\r\n".encode())

            elif cmd == "STORE":
                msg_id = args.split()[0]
                if msg_id in MOCK_MESSAGES:
                    body, flags = MOCK_MESSAGES[msg_id]
                    if "+FLAGS" in args.upper():
                        if "\\SEEN" in args.upper() and "\\Seen" not in flags:
                            flags.append("\\Seen")
                        if "\\DELETED" in args.upper() and "\\Deleted" not in flags:
                            flags.append("\\Deleted")
                    elif "-FLAGS" in args.upper():
                        flags[:] = [f for f in flags if f.upper() not in args.upper()]
                    conn.sendall(f"* {msg_id} FETCH (FLAGS ({' '.join(flags)}))\r\n".encode())
                conn.sendall(f"{tag} OK Store completed\r\n".encode())

            elif cmd == "EXPUNGE":
                deleted = [mid for mid, (_, flags) in MOCK_MESSAGES.items() if "\\Deleted" in flags]
                for mid in deleted:
                    conn.sendall(f"* {mid} EXPUNGE\r\n".encode())
                    del MOCK_MESSAGES[mid]
                conn.sendall(f"{tag} OK Expunge completed\r\n".encode())

            else:
                conn.sendall(f"{tag} BAD Command unrecognized\r\n".encode())


def run_server() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"Mock IMAP server nasłuchuje na {HOST}:{PORT}")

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
