import socket
import signal

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("localhost", 8891))

    print(f"Server started")

    def kill_server(*_args):
        server_socket.close()
        print("Stopping server")
        exit(-1)

    signal.signal(signal.SIGINT, kill_server)

    operand_1 = None
    operand_2 = None
    operator = None

    while True:
        data, client_addr = server_socket.recvfrom(2048)

        data = data.decode()

        print(f"Message from: {client_addr}\n-> {data}")

        if operand_1 is None:
            operand_1 = int(data)
        elif operator is None:
            match data:
                case '-' | '/' | '*': operator = data
                case _: operator = '+'
        elif operand_2 is None:
            operand_2 = int(data)

            output = eval(f"{operand_1}{operator}{operand_2}")
            operand_1 = None
            operand_2 = None
            operator = None
            server_socket.sendto(f"{output}".encode(), client_addr)
            print(f"Send to: {client_addr}, output: {output}")


if __name__ == "__main__":
    main()