#!/usr/bin/env python3
from concurrent.futures import ThreadPoolExecutor
import socket
import sys

STANDARD_RANGE = range(1, 10000)
EXTENDED_RANGE = range(1, 0xFFFF)


def is_port_open(host: str, port: int, timeout=2) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        res = sock.connect_ex((host, port))
        return res == 0


def verbose_port_check(host: str, port: int, timeout=2):
    if is_port_open(host, port, timeout):
        try:
            # Resolve the service name for the given TCP port
            service_name = socket.getservbyport(port, "tcp")
        except (OSError, OverflowError):
            # Fallback if the port has no standard mapping
            service_name = "unknown service"

        print(f"Port {port} is open ({service_name})")


def main() -> int:
    if len(sys.argv) < 2:
        print("No host provided")
        return -1

    host = sys.argv[1]

    with ThreadPoolExecutor(max_workers=1000) as executor:
        for port in EXTENDED_RANGE:
            executor.submit(verbose_port_check, host, port)


if __name__ == "__main__":
    sys.exit(main())