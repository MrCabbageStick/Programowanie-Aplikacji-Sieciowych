import socket


def run_calc_client():
    host = "127.0.0.1"
    port = 2902

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        print(f"UDP Calculator Client initialized for {host}:{port}\n")

        try:
            # Gather mathematical expression components from user
            num1 = input("Enter first number: ")
            operator = input("Enter operator (+, -, *, /): ")
            num2 = input("Enter second number: ")

            # Format message as a simple string, e.g., "10 + 5"
            message = f"{num1} {operator} {num2}"

            # Send expression to the server
            client_socket.sendto(message.encode("utf-8"), (host, port))

            # Receive the calculated result
            data, _ = client_socket.recvfrom(1024)
            print(f"\nResult from server: {data.decode('utf-8')}")

        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    run_calc_client()