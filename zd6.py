import socket
import signal

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("localhost", 8893))

    print(f"Server started")

    def kill_server(*_args):
        server_socket.close()
        print("Stopping server")
        exit(-1)

    signal.signal(signal.SIGINT, kill_server)

    while True:
        
        data, client_addr = server_socket.recvfrom(2048)

        data = data.decode()

        address = socket.gethostbyname(data)

        print(f"Address for '{data}' is '{address}'")

        server_socket.sendto(address.encode(), client_addr)

        print(f"Sent to: {client_addr}")


if __name__ == "__main__":
    main()