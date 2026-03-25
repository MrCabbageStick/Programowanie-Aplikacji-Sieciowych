#!/usr/bin/env python3
import socket

SERVER_HOST = "172.28.211.14"
SERVER_PORT = 2902

SERVER_TUPLE = (SERVER_HOST, SERVER_PORT)

def send_and_receive(text: str) -> str | None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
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
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(5)

    try:
        sock.sendto(input("Number: ").encode(), SERVER_TUPLE)
        sock.sendto(input("Operator: ").encode(), SERVER_TUPLE)
        sock.sendto(input("Number: ").encode(), SERVER_TUPLE)

        resp, _ = sock.recvfrom(1024)

    except socket.error:
        print(f"Unable to connect to server '{SERVER_HOST}' on port {SERVER_PORT}")
        exit(-1)

    print(f"Server: {resp.decode()}")
