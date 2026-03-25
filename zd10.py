import socket

def main():
    hostname = "www.google.com"

    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    udp_socket.sendto(hostname.encode(), ('127.0.0.1', 8893))
    response, _addr = udp_socket.recvfrom(2048)

    print(f"Address for '{hostname}' is '{response.decode()}'")

    udp_socket.close()


if __name__ == "__main__":
    main()