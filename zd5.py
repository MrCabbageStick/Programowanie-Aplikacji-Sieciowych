#!/usr/bin/env python3
import ipaddress
import socket
import sys

def get_addresses(hostname: str) -> list[str]:
    results = socket.getaddrinfo(hostname, None, socket.AF_UNSPEC)
    # Extract addresses and remove duplicates
    addresses = set([result[4][0] for result in results])
    return list(addresses)

def main() -> int:
    if len(sys.argv) < 2:
        print("No hostname provided")
        return -1
    
    try:
        addresses = get_addresses(sys.argv[1])
    except socket.gaierror as e:
        print(f"Error occurred while looking up addresses\n{e}")
        return -2

    if len(addresses) == 0:
        print(f"No addresses found for '{sys.argv[1]}'")
        return -3

    for address in addresses:
        print(address)

    return 0

if __name__ == "__main__":
    sys.exit(main())