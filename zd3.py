import socket


def run_loop_client():
    host = "127.0.0.1"
    port = 2900

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect((host, port))
            print(f"Connected to {host}:{port}")
            print("Type 'exit' or 'quit' to close the connection.\n")

            while True:
                # Get input from user
                message = input("Enter message to send: ")

                # Check for exit condition
                if message.lower() in ["exit", "quit"]:
                    print("Closing connection...")
                    break

                if not message:
                    continue

                # Send and receive data
                client_socket.sendall(message.encode("utf-8"))
                response = client_socket.recv(1024)

                print(f"Server response: {response.decode('utf-8')}\n")

        except ConnectionRefusedError:
            print(f"Could not connect to server at {host}:{port}")
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    run_loop_client()