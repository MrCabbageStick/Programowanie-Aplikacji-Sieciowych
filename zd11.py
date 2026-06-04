import socket
import base64

if __name__ == '__main__':
    host = 'interia.pl'
    port = 110
    
    msg_num = input("Enter the message number that contains an image attachment: ")
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    
    try:
        sock.connect((host, port))
        sock.recv(1024)
        sock.sendall(b"USER chilleraiutopiaXxX@interia.pl\r\n")
        sock.recv(1024)
        sock.sendall(b"PASS 81x4tbc370NHn39hcw\r\n")
        sock.recv(1024)
        
        sock.sendall(f"RETR {msg_num}\r\n".encode('utf-8'))
        msg_data = b""
        while b"\r\n.\r\n" not in msg_data:
            msg_data += sock.recv(4096)
            
        lines = msg_data.decode('utf-8', errors='ignore').split('\r\n')
        
        filename = "test_image_download.jpg"
        b64_content = []
        is_attachment_section = False
        
        for i, line in enumerate(lines):
            if 'filename="' in line.lower():
                start = line.find('filename="') + 10
                end = line.find('"', start)
                if end != -1:
                    filename = line[start:end]
            
            if 'content-transfer-encoding: base64' in line.lower():
                is_attachment_section = True
                continue
                
            if is_attachment_section:
                if line == "" and len(b64_content) == 0:
                    continue
                if line.startswith("--") or line == ".":
                    break
                b64_content.append(line)
                
        if b64_content:
            raw_b64 = "".join(b64_content)
            image_bytes = base64.b64decode(raw_b64)
            
            with open(filename, 'wb') as f:
                f.write(image_bytes)
            print(f"Attachment successfully saved as: {filename}")
        else:
            print("No Base64 attachment found in this message.")
            
        sock.sendall(b"QUIT\r\n")
        sock.recv(1024)
        
    except socket.error as e:
        print(f"Socket error: {e}")
    except Exception as e:
        print(f"Error parsing attachment: {e}")
    finally:
        sock.close()