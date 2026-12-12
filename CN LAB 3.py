import socket


client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(5)
server_address = ("127.0.0.1", 12345)

print("UDP Client Started - UDP_clinte.py:8")

try:
    while True:
        message = input("Enter message (exit to quit): ")

        if message.lower() == "exit":
            break

        client_socket.sendto(message.encode(), server_address)

        try:
            response, _ = client_socket.recvfrom(1024)
            print("Server Response: - UDP_clinte.py:21", response.decode())
        except socket.timeout:
            print("Server did not respond within 5 seconds. - UDP_clinte.py:23")
finally:
    client_socket.close()