import socket


def run_calc_server():
    host = "127.0.0.1"
    port = 22902

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
        server_socket.bind((host, port))
        print(f"UDP Calculator Server listening on {host}:{port}...")

        while True:
            data, addr = server_socket.recvfrom(1024)
            expression = data.decode("utf-8")
            print(f"Received expression: '{expression}' from {addr}")

            try:
                # Basic parsing and evaluation of the string expression
                parts = expression.split()
                if len(parts) != 3:
                    raise ValueError("Invalid format")

                num1 = float(parts[0])
                op = parts[1]
                num2 = float(parts[2])

                if op == "+":
                    res = num1 + num2
                elif op == "-":
                    res = num1 - num2
                elif op == "*":
                    res = num1 * num2
                elif op == "/":
                    res = num1 / num2 if num2 != 0 else "Error: Division by zero"
                else:
                    res = "Error: Invalid operator"

                response = str(res)
            except Exception:
                response = "Error: Use format 'number operator number'"

            server_socket.sendto(response.encode("utf-8"), addr)


if __name__ == "__main__":
    run_calc_server()