import socket


def run_ws_handshake():
    host, port = "127.0.0.1", 8080

    req = (
        "GET / HTTP/1.1\r\n"
        f"Host: {host}:{port}\r\n"
        "Upgrade: websocket\r\n"
        "Connection: Upgrade\r\n"
        "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n"
        "Sec-WebSocket-Version: 13\r\n\r\n"
    )

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((host, port))
            s.sendall(req.encode())
            resp = s.recv(4096)
            print(resp.decode())
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run_ws_handshake()