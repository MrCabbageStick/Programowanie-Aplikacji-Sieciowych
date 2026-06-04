import socket

if __name__ == '__main__':
    host = 'interia.pl'
    port = 110
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    
    try:
        sock.connect((host, port))
        sock.recv(1024)
        sock.sendall(b"USER chilleraiutopiaXxX@interia.pl\r\n")
        sock.recv(1024)
        sock.sendall(b"PASS 81x4tbc370NHn39hcw\r\n")
        sock.recv(1024)
        
        sock.sendall(b"LIST\r\n")
        list_data = b""
        while b"\r\n.\r\n" not in list_data:
            list_data += sock.recv(4096)
            
        lines = list_data.decode('utf-8').split('\r\n')
        largest_id = None
        max_size = -1
        
        for line in lines[1:-2]:
            parts = line.split()
            if len(parts) == 2:
                msg_id = parts[0]
                size = int(parts[1])
                if size > max_size:
                    max_size = size
                    largest_id = msg_id
                    
        if largest_id:
            print(f"Retrieving largest message (ID: {largest_id}, Size: {max_size} bytes)")
            sock.sendall(f"RETR {largest_id}\r\n".encode('utf-8'))
            
            msg_data = b""
            while b"\r\n.\r\n" not in msg_data:
                msg_data += sock.recv(4096)
                
            print(msg_data.decode('utf-8', errors='ignore').strip())
        
        sock.sendall(b"QUIT\r\n")
        sock.recv(1024)
        
    except socket.error as e:
        print(f"Socket error: {e}")
    finally:
        sock.close()