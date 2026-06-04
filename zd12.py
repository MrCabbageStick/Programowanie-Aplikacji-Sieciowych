#!/usr/bin/env python3
import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 2908

MESSAGE_LENGTH = 20


def send_exact_bytes(sock: socket.socket, data: bytes) -> bool:
    total_sent = 0
    while total_sent < MESSAGE_LENGTH:
        # Send remaining chunk of data
        sent = sock.send(data[total_sent:])
        if sent == 0:
            # Socket connection was broken by the server
            return False
        total_sent += sent
    return True


def recv_exact_bytes(sock: socket.socket) -> bytes | None:
    chunks = []
    bytes_received = 0
    while bytes_received < MESSAGE_LENGTH:
        # Read only what is left to read, never overflow MESSAGE_LENGTH
        remaining = MESSAGE_LENGTH - bytes_received
        chunk = sock.recv(remaining)

        if not chunk:
            # Remote end closed connection prematurely
            return None

        chunks.append(chunk)
        bytes_received += len(chunk)

    return b"".join(chunks)


def send_and_receive(text: str) -> str | None:
    # Truncate to 20
    if len(text) > MESSAGE_LENGTH:
        text = text[0:MESSAGE_LENGTH]
    # Fill to 20
    elif len(text) < MESSAGE_LENGTH:
        text = text + (" " * (MESSAGE_LENGTH - len(text)))

    raw_data = text.encode("utf-8")

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)

    try:
        sock.connect((SERVER_HOST, SERVER_PORT))

        if not send_exact_bytes(sock, raw_data):
            print("Connection broken during sending.")
            return None

        resp_bytes = recv_exact_bytes(sock)

        sock.close()

        if resp_bytes is None:
            print("Connection closed by server before receiving full frame.")
            return None

        return resp_bytes.decode("utf-8")

    except socket.error as e:
        print(e)
        return None


if __name__ == "__main__":
    too_long_message = "This is a too long message"
    too_short_message = "Am too short"

    if (resp := send_and_receive(too_short_message)) is None:
        print("Unable to send too_short_message")
    else:
        print(f"Received (len={len(resp)}): '{resp}'")

    if (resp := send_and_receive(too_long_message)) is None:
        print("Unable to send too_long_message")
    else:
        print(f"Received (len={len(resp)}): '{resp}'")