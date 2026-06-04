import socket
import sys
import time

TARGET_HOST = "127.0.0.1"
HIDDEN_TCP_PORT = 2913
UDP_TIMEOUT = 0.2


def find_knock_ports() -> list[int]:
    knock_ports: list[int] = []

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp_sock:
        udp_sock.settimeout(UDP_TIMEOUT)

        candidate_ports = [p for p in range(1, 65536) if str(p).endswith("666")]
        print(f"Sprawdzam {len(candidate_ports)} portów UDP kończących się na 666 …")

        for port in candidate_ports:
            try:
                udp_sock.sendto(b"PING", (TARGET_HOST, port))
                response, _ = udp_sock.recvfrom(1024)

                if response.decode("utf-8").strip() == "PONG":
                    print(f"  PONG na porcie UDP {port}")
                    knock_ports.append(port)

            except socket.timeout:
                pass
            except OSError:
                pass

    return knock_ports


def connect_hidden_service() -> str | None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tcp_sock:
        tcp_sock.settimeout(5)
        try:
            tcp_sock.connect((TARGET_HOST, HIDDEN_TCP_PORT))
            data = tcp_sock.recv(1024)
            return data.decode("utf-8").strip()
        except ConnectionRefusedError:
            return None
        except socket.timeout:
            return None


def main() -> int:
    knock_ports = find_knock_ports()

    if not knock_ports:
        print("Nie znaleziono żadnego portu sekwencji - port TCP może pozostać zamknięty.")
    else:
        print(f"\nZnalezione porty sekwencji: {knock_ports}")

    print("\nCzekam 1 sekundę przed próbą połączenia TCP …")
    time.sleep(1)

    message = connect_hidden_service()

    if message is None:
        print(f"Nie udało się połączyć z ukrytym portem TCP {HIDDEN_TCP_PORT}.")
        return -1

    print(f"\nOdpowiedź ukrytej usługi: {message}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
