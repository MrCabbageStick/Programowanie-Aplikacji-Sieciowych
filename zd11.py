#!/usr/bin/env python3
import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 2908

MESSAGE_LENGTH = 20

def send_and_receive(text: str) -> str | None:
    # Truncate to 20
    if len(text) > MESSAGE_LENGTH:
        text = text[0:MESSAGE_LENGTH]
    # Fill to 20
    elif len(text) < MESSAGE_LENGTH:
        text = text + (" " * (MESSAGE_LENGTH - len(text)))
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)

    try:
        sock.connect((SERVER_HOST, SERVER_PORT))
        sock.send(text.encode())
        resp = sock.recv(1024)
        sock.close()
        return resp.decode()
    except socket.error as e:
        print(e)
        return None
    

if __name__ == "__main__":
    too_long_message = "This is a too long message"
    too_short_message = "Am too short"

    if (resp := send_and_receive(too_short_message)) is None:
        print("Unable to send too_short_message")
    else:
        print(resp)

    if (resp := send_and_receive(too_long_message)) is None:
        print("Unable to send too_long_message")
    else:
        print(resp)
    
    # print(send_and_receive("Womp womp"))
