import socket

def main():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    udp_socket.sendto(b"www.google.com", ('127.0.0.1', 8893))
    response, _addr = udp_socket.recvfrom(2048)

    print(f"Address for 'www.google.com' is '{response.decode()}'")

    udp_socket.close()


if __name__ == "__main__":
    main()