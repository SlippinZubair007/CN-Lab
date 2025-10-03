import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('127.0.0.1', 2000)

print("UDP Check-in/Check-out Client")
print("===========================================================================")
print("Format: YY-AAAA-CI (check in) or YY-AAAA-CO (check out)")
print("Example: 12-4159-CI or 12-4159-CO")
print("Type 'exit' to quit")
print("===========================================================================")

try:
    while True:
        client_message = input("\nEnter Message: ").strip()

        if client_message.lower() == 'exit':
            break

        if not client_message:
            print("Please enter a message")
            continue

        sock.sendto(client_message.encode(), server_address)
        print(f"Sent: {client_message}")

       
        sock.settimeout(10.0)
        try:
            server_message, _ = sock.recvfrom(2000)
            print(f"Server: {server_message.decode()}")
        except socket.timeout:
            print("Server timeout - no response")

except KeyboardInterrupt:
    print("\nClient closing...")
except Exception as e:
    print(f"Error: {e}")
finally:
    sock.close()
    print("Client closed.")
