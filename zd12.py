#!/usr/bin/env python3
import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 2908
MESSAGE_LENGTH = 20

def send_and_receive(text: str) -> str | None:
    formatted_text = text[:MESSAGE_LENGTH].ljust(MESSAGE_LENGTH)
    data_to_send = formatted_text.encode()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(5)
        try:
            sock.connect((SERVER_HOST, SERVER_PORT))
            
            sock.sendall(data_to_send)

            chunks = []
            bytes_recd = 0
            while bytes_recd < MESSAGE_LENGTH:
                chunk = sock.recv(min(MESSAGE_LENGTH - bytes_recd, 1024))
                if not chunk:
                    raise RuntimeError("Socket connection broken")
                chunks.append(chunk)
                bytes_recd += len(chunk)
            
            return b"".join(chunks).decode()

        except (socket.error, RuntimeError) as e:
            print(f"Connection error: {e}")
            return None

if __name__ == "__main__":
    messages = [
        "Am too short",
        "This is a too long message",
        "Exact 20 chars here!"
    ]

    for msg in messages:
        print(f"Sending: '{msg}'")
        if (resp := send_and_receive(msg)) is None:
            print(f"Result: Failed\n")
        else:
            print(f"Result: Received '{resp}'\n")