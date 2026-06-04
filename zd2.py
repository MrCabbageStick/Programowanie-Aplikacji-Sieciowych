import socket


def run_tcp_client():
    host = "127.0.0.1"
    port = 2900
    message = "Hello from TCP Client!"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect((host, port))
            print(f"Connected to server at {host}:{port}")

            client_socket.sendall(message.encode("utf-8"))
            print(f"Sent: {message}")

            response = client_socket.recv(1024)
            print(f"Received: {response.decode('utf-8')}")

        except ConnectionRefusedError:
            print(
                f"Connection refused. Make sure a TCP server is running on {host}:{port}"
            )
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    run_tcp_client()