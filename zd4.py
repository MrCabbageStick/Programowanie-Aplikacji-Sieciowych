#!/usr/bin/env python3
import ipaddress
import socket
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
    
    try:
        hosts = socket.gethostbyaddr(str(ip))
    except socket.herror as e:
        print(f"Error occurred while looking up hosts\n{e}")
        return -3

    if len(hosts) == 0:
        print(f"No host names found for '{ip}'")
        return -4

    # Print primary hostname hosts[0] and aliases hosts[1]
    for host in [hosts[0], *hosts[1]]:
        print(host)

    return 0

if __name__ == "__main__":
    sys.exit(main())