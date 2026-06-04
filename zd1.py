import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 2912


def run_guessing_client() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(10)

        try:
            sock.connect((SERVER_HOST, SERVER_PORT))
            print(f"Połączono z serwerem {SERVER_HOST}:{SERVER_PORT}")
            print("Wpisz liczbę całkowitą, aby spróbować odgadnąć wylosowaną wartość.\n")

            while True:
                guess = input("Twoja liczba: ").strip()

                if not guess:
                    continue

                sock.sendall(guess.encode("utf-8"))

                response = sock.recv(1024).decode("utf-8").strip()
                print(f"Serwer: {response}\n")

                # Detect win condition based on common server responses
                lower = response.lower()
                if "congratulations" in lower or "correct" in lower or "zgad" in lower:
                    break

        except ConnectionRefusedError:
            print(f"Odmowa połączenia - upewnij się, że serwer działa pod {SERVER_HOST}:{SERVER_PORT}.")
        except socket.timeout:
            print("Przekroczono czas oczekiwania na odpowiedź serwera.")
        except Exception as e:
            print(f"Wystąpił błąd: {e}")


if __name__ == "__main__":
    run_guessing_client()
