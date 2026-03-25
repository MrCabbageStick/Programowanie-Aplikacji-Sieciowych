import socket

def main():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    udp_socket.sendto(b"6", ('127.0.0.1', 8891))
    udp_socket.sendto(b"+", ('127.0.0.1', 8891))
    udp_socket.sendto(b"7", ('127.0.0.1', 8891))

    response, _addr = udp_socket.recvfrom(2048)
    print(f"6+7={response}")

    udp_socket.close()


if __name__ == "__main__":
    main()