import base64
import hashlib
import socket


def run_ws_server():
    host, port = "127.0.0.1", 8080
    guid = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen(1)
        print(f"WS Server listening on {host}:{port}")

        conn, addr = server.accept()
        with conn:
            req = conn.recv(4096).decode()
            key = ""
            for line in req.split("\r\n"):
                if line.startswith("Sec-WebSocket-Key:"):
                    key = line.split(":")[1].strip()

            accept_val = base64.b64encode(
                hashlib.sha1((key + guid).encode()).digest()
            ).decode()
            resp = (
                "HTTP/1.1 101 Switching Protocols\r\n"
                "Upgrade: websocket\r\n"
                "Connection: Upgrade\r\n"
                f"Sec-WebSocket-Accept: {accept_val}\r\n\r\n"
            )
            conn.sendall(resp.encode())

            while True:
                data = conn.recv(4096)
                if not data or (data[0] & 0x0F) == 8:
                    break

                payload_len = data[1] & 0x7F
                offset = 2

                if payload_len == 126:
                    payload_len = int.from_bytes(data[2:4], "big")
                    offset = 4
                elif payload_len == 127:
                    payload_len = int.from_bytes(data[2:10], "big")
                    offset = 10

                has_mask = (data[1] & 0x80) == 0x80
                if has_mask:
                    mask = data[offset : offset + 4]
                    offset += 4
                    raw_payload = data[offset : offset + payload_len]
                    payload = bytes(b ^ mask[i % 4] for i, b in enumerate(raw_payload))
                else:
                    payload = data[offset : offset + payload_len]

                out_frame = bytearray([0x81])
                if payload_len <= 125:
                    out_frame.append(payload_len)
                elif payload_len <= 65535:
                    out_frame.append(126)
                    out_frame.extend(payload_len.to_bytes(2, "big"))
                else:
                    out_frame.append(127)
                    out_frame.extend(payload_len.to_bytes(8, "big"))

                out_frame.extend(payload)
                conn.sendall(out_frame)


if __name__ == "__main__":
    run_ws_server()