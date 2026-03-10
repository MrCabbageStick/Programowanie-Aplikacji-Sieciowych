#!/usr/bin/env python3
from concurrent.futures import ThreadPoolExecutor
import socket
import sys

STANDARD_RANGE = range(1, 10000)
EXTENDED_RANGE = range(1, 0xff_ff)

def is_port_open(host: str, port: int, timeout=2) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        res = sock.connect_ex((host, port))
        return res == 0
    
def verbose_port_check(host: str, port: int, timeout=2):
    if is_port_open(host, port, timeout):
        print(f"Port {port} is open")

def main() -> int:
    if len(sys.argv) < 2:
        print("No host provided")
        return -1
    
    host = sys.argv[1]
    
    # Waiting 2 seconds for almost every function call would take a long time
    # concurrency for the win
    with ThreadPoolExecutor(max_workers=1000) as executor:
        for port in EXTENDED_RANGE:
            executor.submit(verbose_port_check, host, port)


if __name__ == "__main__":
    sys.exit(main())