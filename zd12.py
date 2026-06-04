import socket

if __name__ == '__main__':
    host = '127.0.0.1'
    port = 8183
    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        server_socket.bind((host, port))
        server_socket.listen(1)
        print(f"Mock POP3 Server listening on {host}:{port}...")
        
        while True:
            client_socket, client_address = server_socket.accept()
            print(f"Connection from {client_address}")
            
            try:
                client_socket.sendall(b"+OK Mock POP3 server ready\r\n")
                
                while True:
                    data = client_socket.recv(1024)
                    if not data:
                        break
                        
                    msg = data.decode('utf-8').strip()
                    print(f"Client: {msg}")
                    upper_msg = msg.upper()
                    
                    if upper_msg.startswith("USER"):
                        client_socket.sendall(b"+OK User accepted\r\n")
                    elif upper_msg.startswith("PASS"):
                        client_socket.sendall(b"+OK Pass accepted. Welcome.\r\n")
                    elif upper_msg == "STAT":
                        client_socket.sendall(b"+OK 2 5000\r\n")
                    elif upper_msg == "LIST":
                        client_socket.sendall(b"+OK 2 messages\r\n1 2000\r\n2 3000\r\n.\r\n")
                    elif upper_msg.startswith("RETR"):
                        client_socket.sendall(b"+OK Message follows\r\nFrom: mock@server.local\r\nSubject: Test\r\n\r\nThis is a mock message.\r\n.\r\n")
                    elif upper_msg == "QUIT":
                        client_socket.sendall(b"+OK Server signing off\r\n")
                        break
                    else:
                        client_socket.sendall(b"-ERR Unknown command\r\n")
                        
            finally:
                client_socket.close()
                
    except socket.error as e:
        print(f"Socket error: {e}")
    except KeyboardInterrupt:
        print("\nServer shutting down.")
    finally:
        server_socket.close()