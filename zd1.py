import socket
from datetime import datetime
import signal

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("localhost", 8888))
    
    server_socket.listen(5)

    print(f"Server started")

    def kill_server(*_args):
        server_socket.close()
        print("Stopping server")
        exit(-1)

    signal.signal(signal.SIGINT, kill_server)

    while True:
        client_socket, client_addr = server_socket.accept()

        print(f"Client connected: {client_addr}")

        _data = client_socket.recv(2048)

        time = datetime.now().isoformat()

        client_socket.send(time.encode())
        client_socket.close()

        print(f"Connection closed: {client_addr}")


if __name__ == "__main__":
    main()