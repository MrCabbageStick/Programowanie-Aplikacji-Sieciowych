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
        
        sock.sendall(b"STAT\r\n")
        stat_response = sock.recv(1024).decode('utf-8').strip()
        print(f"STAT (Total messages and size): {stat_response}")
        
        sock.sendall(b"LIST\r\n")
        list_data = b""
        while b"\r\n.\r\n" not in list_data:
            list_data += sock.recv(4096)
            
        print("LIST (Individual message sizes):")
        print(list_data.decode('utf-8').strip())
        
        sock.sendall(b"QUIT\r\n")
        sock.recv(1024)
        
    except socket.error as e:
        print(f"Socket error: {e}")
    finally:
        sock.close()