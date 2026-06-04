import socket

def run_udp_client():
    host = "127.0.0.1"
    port = 2901
    message = "Hello UDP Server!"

    # Create a UDP socket (IPv4, DATAGRAM)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        try:
            client_socket.sendto(message.encode("utf-8"), (host, port))
            print(f"Sent: {message} to {host}:{port}")

            data, server = client_socket.recvfrom(1024)
            print(f"Received: {data.decode('utf-8')} from {server}")

        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_udp_client()