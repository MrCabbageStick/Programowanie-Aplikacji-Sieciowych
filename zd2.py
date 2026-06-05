import socket


def run_ws_short_client():
    host, port = "127.0.0.1", 8080
    msg = "Hello WS"
    payload = msg.encode()

    # Frame creation: FIN + Text opcode (0x81) and Mask bit + length (0x80 | len)
    frame = bytearray([0x81, 0x80 | len(payload)])
    mask = b"\x11\x22\x33\x44"
    frame.extend(mask)
    frame.extend(b ^ mask[i % 4] for i, b in enumerate(payload))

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

            # Properly read the HTTP Handshake response until \r\n\r\n
            handshake_response = b""
            while b"\r\n\r\n" not in handshake_response:
                chunk = s.recv(1)
                if not chunk:
                    break
                handshake_response += chunk

            print("Handshake completed successfully.")

            # Send the data frame
            s.sendall(frame)

            # Receive the server's response frame
            resp_frame = s.recv(1024)
            if len(resp_frame) >= 2:
                res_len = resp_frame[1] & 0x7F
                # Servers do not mask responses to clients (Mask bit is 0)
                print("Server echo:", resp_frame[2 : 2 + res_len].decode())
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run_ws_short_client()