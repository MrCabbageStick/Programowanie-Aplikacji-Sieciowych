import socket
import sys

def is_port_open(host: str, port: int, timeout=2) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, port)) == 0


def get_service(port: int) -> str:
    try:
        # tries TCP service first
        return socket.getservbyport(port, "tcp")
    except OSError:
        try:
            # fallback to UDP (optional)
            return socket.getservbyport(port, "udp")
        except OSError:
            return "unknown service"


def main() -> int:
    if len(sys.argv) < 3:
        print("No host or port provided")
        return -1

    host = sys.argv[1]

    try:
        port = int(sys.argv[2])
    except ValueError:
        print(f"Invalid port: {sys.argv[2]}")
        return -2

    service = get_service(port)

    if is_port_open(host, port):
        print(f"Port {port} is OPEN on host '{host}' ({service})")
        return 0
    else:
        print(f"Port {port} is CLOSED on host '{host}' ({service})")
        return -3


if __name__ == "__main__":
    sys.exit(main())