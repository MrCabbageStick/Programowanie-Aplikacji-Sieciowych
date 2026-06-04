import random
import socket
import sys

HOST = "127.0.0.1"
PORT = 2912


def handle_client(client_socket: socket.socket, target: int) -> bool:
    with client_socket:
        while True:
            data = client_socket.recv(1024)
            if not data:
                return False

            message = data.decode("utf-8").strip()

            try:
                guess = int(message)
            except ValueError:
                client_socket.sendall(
                    f"Błąd: '{message}' nie jest liczbą całkowitą.\n".encode("utf-8")
                )
                continue

            if guess < target:
                client_socket.sendall(b"Za mala\n")
            elif guess > target:
                client_socket.sendall(b"Za duza\n")
            else:
                client_socket.sendall(b"Zgadles! Congratulations.\n")
                return True


def run_server() -> int:
    target = random.randint(1, 100)
    print(f"[Serwer] Wylosowana liczba: {target}  (zakres 1-100)")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)
        print(f"[Serwer] Nasłuchuje na {HOST}:{PORT} …\n")

        try:
            while True:
                client_socket, client_address = server_socket.accept()
                print(f"[Serwer] Połączenie od {client_address}")

                if handle_client(client_socket, target):
                    print("[Serwer] Liczba odgadnięta. Kończę działanie.")
                    return 0

        except KeyboardInterrupt:
            print("\n[Serwer] Przerwano przez użytkownika.")
            return 0


if __name__ == "__main__":
    sys.exit(run_server())
