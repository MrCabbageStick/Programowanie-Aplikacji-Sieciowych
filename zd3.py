#!/usr/bin/env python3
import ipaddress
from ipaddress import IPv4Address
import sys

def main() -> int:
    if len(sys.argv) < 2:
        print("No IP address provided")
        return -1
    
    try:
        ip = ipaddress.ip_address(sys.argv[1])
    except ValueError as _:
        print(f"'{sys.argv[1]}' is not a correct IP address")
        return -2
    
    ip_type = "IPv4" if isinstance(ip, IPv4Address) else "IPv6"

    print(f"'{sys.argv[1]}' is a correct {ip_type} address")

    return 0

if __name__ == "__main__":
    sys.exit(main())