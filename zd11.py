#!/usr/bin/env python3
import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 2908


def send_and_receive(text: str) -> str | None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)

    # Format the message to be exactly 20 characters long
    # If too short: pads with spaces to the right
    # If too long: truncates to 20 characters
    formatted_text = text.ljust(20)[:20]

    try:
        sock.connect((SERVER_HOST, SERVER_PORT))

        sock.sendall(formatted_text.encode("utf-8"))

        # Receiving 20 bytes response
        resp = sock.recv(20)
        return resp.decode("utf-8")
    except socket.error as e:
        print(e)
        return None


if __name__ == "__main__":
    # Test cases: uncomment to test different messages
    test_msg = "Short msg"  # Will be padded with spaces
    # test_msg = "This message is way too long for this server"  # Will be truncated

    resp = send_and_receive(test_msg)

    if resp is None:
        print(
            f"Unable to connect to server '{SERVER_HOST}' on port {SERVER_PORT}"
        )
        exit(-1)

    print(f"Received response (len={len(resp)}): '{resp}'")