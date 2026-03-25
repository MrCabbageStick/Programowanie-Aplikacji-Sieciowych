import socket

def main():
    address = "127.0.0.1"

    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    udp_socket.sendto(address.encode(), ('127.0.0.1', 8892))
    response, _addr = udp_socket.recvfrom(2048)
    print(f"Hostname for '{address}' is '{response.decode()}'")

    udp_socket.close()


if __name__ == "__main__":
    main()