import socket

def get_current_datetime():
    host = "time.nist.gov"
    port = 13
    timeout = 5

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.settimeout(timeout)

            print(f"Connecting to {host} on port {port}...")
            s.connect((host, port))

            response = s.recv(1024)

            decoded_response = response.decode("utf-8").strip()

            print("\n--- Server Response ---")
            print(decoded_response)
            print("-----------------------")

        except socket.timeout:
            print(
                f"\nError: Connection timed out."
            )
        except Exception as e:
            print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    get_current_datetime()