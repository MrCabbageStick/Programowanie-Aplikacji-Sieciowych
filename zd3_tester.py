import socket

def main():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    message = b"Hello there!"

    udp_socket.sendto(message, ('127.0.0.1', 8890))
    print(f"Sent: {message}")

    response, _addr = udp_socket.recvfrom(2048)
    print(f"Received: {response}")

    udp_socket.close()


if __name__ == "__main__":
    main()