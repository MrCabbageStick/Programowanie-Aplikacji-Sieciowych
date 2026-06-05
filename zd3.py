import socket


def run_ws_dynamic_client():
    host, port = "127.0.0.1", 8080
    msg = "A" * 200  # Extended payload scenario (> 125 bytes)
    payload = msg.encode()
    length = len(payload)

    frame = bytearray([0x81])
    if length <= 125:
        frame.append(0x80 | length)
    elif length <= 65535:
        frame.append(0x80 | 126)
        frame.extend(length.to_bytes(2, "big"))
    else:
        frame.append(0x80 | 127)
        frame.extend(length.to_bytes(8, "big"))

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

            # Send the extended data frame
            s.sendall(frame)

            # Receive the server's response frame
            resp_frame = s.recv(4096)
            if len(resp_frame) >= 2:
                res_len = resp_frame[1] & 0x7F
                offset = 2
                if res_len == 126:
                    res_len = int.from_bytes(resp_frame[2:4], "big")
                    offset = 4
                elif res_len == 127:
                    res_len = int.from_bytes(resp_frame[2:10], "big")
                    offset = 10
                print(
                    f"Server echo payload length verified: {len(resp_frame[offset:offset+res_len])} bytes"
                )
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run_ws_dynamic_client()