import socket


def run_hostname_client():
    host = "127.0.0.1"
    port = 2907

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        print(f"UDP Hostname-to-IP Client initialized for {host}:{port}\n")

        try:
            hostname_to_resolve = input("Enter hostname to resolve: ").strip()

            if not hostname_to_resolve:
                print("Hostname cannot be empty.")
                return

            # Send the hostname to the server
            client_socket.sendto(hostname_to_resolve.encode("utf-8"), (host, port))

            # Receive the IP address from the server
            data, _ = client_socket.recvfrom(1024)
            print(f"\nIP Address from server: {data.decode('utf-8')}")

        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    run_hostname_client()