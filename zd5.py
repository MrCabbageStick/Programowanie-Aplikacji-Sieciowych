import socket


def run_loop_udp_client():
    host = "127.0.0.1"
    port = 2901

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        print(f"UDP Client ready for {host}:{port}")
        print("Type 'exit' or 'quit' to stop.\n")

        while True:
            message = input("Enter message to send: ")

            if message.lower() in ["exit", "quit"]:
                print("Exiting...")
                break

            if not message:
                continue

            try:
                client_socket.sendto(message.encode("utf-8"), (host, port))

                # Receive response (blocks until data arrives)
                data, server = client_socket.recvfrom(1024)
                print(f"Server response: {data.decode('utf-8')}\n")

            except Exception as e:
                print(f"An error occurred: {e}")
                break


if __name__ == "__main__":
    run_loop_udp_client()