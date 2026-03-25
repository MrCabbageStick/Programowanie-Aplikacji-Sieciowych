#!/usr/bin/env python3
import ipaddress
import socket
import sys

def is_port_open(host: str, port: int, timeout=2) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        res = sock.connect_ex((host, port))
        return res == 0

def main() -> int:
    if len(sys.argv) < 3:
        print("No host or port provided")
        return -1
    
    host = sys.argv[1]
    try:
        port = int(sys.argv[2])
    except: 
        print(f"'{port}' is not a correct port")
        return -2
    
    if is_port_open(host, port):
        print(f"Port {port} is open on host '{host}'")
        return 0
    else:
        print(f"Port {port} is CLOSED on host '{host}'")
        return -3

if __name__ == "__main__":
    sys.exit(main())