import select
import socket
import sys

HOST = "127.0.0.1"
TCP_PORT = 2914
UDP_PORT = 2915


def run_server() -> int:
    tcp_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    tcp_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        tcp_sock.bind((HOST, TCP_PORT))
        tcp_sock.listen(5)

        udp_sock.bind((HOST, UDP_PORT))

        print(f"Serwer benchmark uruchomiony  TCP:{TCP_PORT}  UDP:{UDP_PORT}")
        print("Zatrzymaj przez Ctrl+C.\n")

        inputs: list[socket.socket] = [tcp_sock, udp_sock]

        while True:
            readable, _, _ = select.select(inputs, [], [])

            for s in readable:
                if s is tcp_sock:
                    client, addr = tcp_sock.accept()
                    inputs.append(client)
                    print(f"  TCP klient połączony: {addr}")

                elif s is udp_sock:
                    udp_sock.recvfrom(4096)

                else:
                    data = s.recv(4096)
                    if not data:
                        inputs.remove(s)
                        s.close()

    except KeyboardInterrupt:
        print("\nZatrzymuję serwer …")
        return 0
    except OSError as e:
        print(f"Błąd gniazda: {e}")
        return -1
    finally:
        tcp_sock.close()
        udp_sock.close()


if __name__ == "__main__":
    sys.exit(run_server())
