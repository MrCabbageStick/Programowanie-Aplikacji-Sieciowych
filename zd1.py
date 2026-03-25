#!/usr/bin/env python3
import socket

TIME_SERVER_HOST = "time.nist.gov"
TIME_SERVER_PORT = 13

def get_time() -> str | None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)

    try:
        sock.connect((TIME_SERVER_HOST, TIME_SERVER_PORT))
        resp = sock.recv(1024)
        return resp.decode()
    except socket.error as e:
        return None
    

if __name__ == "__main__":
    time = get_time()

    if time is None:
        print(f"Unable to connect to server '{TIME_SERVER_HOST}' on port {TIME_SERVER_PORT}")
        exit(-1)
    
    print(time)
