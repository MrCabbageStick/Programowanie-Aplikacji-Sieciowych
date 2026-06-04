import socket
import sys
import time

HOST = "127.0.0.1"
TCP_PORT = 2914
UDP_PORT = 2915

PACKET_COUNT = 10_000
PAYLOAD = b"BENCHMARK_DATA_PACKET"


def benchmark_tcp(packet_count: int) -> float:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, TCP_PORT))

        start = time.perf_counter()
        for _ in range(packet_count):
            sock.sendall(PAYLOAD)
        elapsed = time.perf_counter() - start

    return elapsed


def benchmark_udp(packet_count: int) -> float:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        start = time.perf_counter()
        for _ in range(packet_count):
            sock.sendto(PAYLOAD, (HOST, UDP_PORT))
        elapsed = time.perf_counter() - start

    return elapsed


def main() -> int:
    print(f"Testowanie TCP ({PACKET_COUNT:,} pakietów) …")
    try:
        tcp_time = benchmark_tcp(PACKET_COUNT)
    except ConnectionRefusedError:
        print(f"Nie można połączyć z serwerem TCP na {HOST}:{TCP_PORT}.")
        print("Upewnij się, że serwer (zd5_4_server.py) jest uruchomiony.")
        return -1

    print(f"Testowanie UDP ({PACKET_COUNT:,} pakietów) …")
    udp_time = benchmark_udp(PACKET_COUNT)

    return 0


if __name__ == "__main__":
    sys.exit(main())
