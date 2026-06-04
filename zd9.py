import socket


def run_dns_client():
    host = "127.0.0.1"
    port = 2906

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        print(f"UDP IP-to-Hostname Client initialized for {host}:{port}\n")

        try:
            ip_to_resolve = input("Enter IP address to resolve: ").strip()

            if not ip_to_resolve:
                print("IP address cannot be empty.")
                return

            # Send the IP address to the server
            client_socket.sendto(ip_to_resolve.encode("utf-8"), (host, port))

            # Receive the hostname from the server
            data, _ = client_socket.recvfrom(1024)
            print(f"\nHostname from server: {data.decode('utf-8')}")

        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    run_dns_client()