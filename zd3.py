#!/usr/bin/env python3
import socket

SERVER_HOST = "172.28.211.14"
SERVER_PORT = 2900

def send_and_receive(text: str) -> str | None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)

    try:
        sock.connect((SERVER_HOST, SERVER_PORT))
        sock.send(text.encode())

        resp = sock.recv(1024)
        return resp.decode()
    except socket.error as e:
        print(e)
        return None
    

if __name__ == "__main__":

    while True:
        resp = send_and_receive(input("You: "))

        if resp is None:
            print(f"Unable to connect to server '{SERVER_HOST}' on port {SERVER_PORT}")
            exit(-1)
    
        print(f"Server: {resp}")
