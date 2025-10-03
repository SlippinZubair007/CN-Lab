import pickle
import socket

def mult(A,B):
    m, n = len(A), len(A[0])
    n2, p = len(B), len(B[0])

    # Initialize result matrix C (m x p)
    C = [[0 for _ in range(p)] for _ in range(m)]

    for i in range(m):
        for j in range(p):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C

    # Create a UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Bind the socket to the server address and port
server_address = ('127.0.0.1', 2000)
sock.bind(server_address)

print("Socket created and bound")
print("Listening for messages...\n")

while True:
        try:
            # Receive the message from the client
            client_message, client_address = sock.recvfrom(2000)
            print(f"Received message from IP: {client_address[0]} and Port No: {client_address[1]}")
            matrices = pickle.loads(client_message)
            A,B=matrices

            if len(A[0])!=len(B):
                client_message=b"Matrix multiplication not possible"
            else:
                print(mult(A,B))
                client_message=b"Matrix multiplication successful"

            # Send the message back to the client
            sock.sendto(client_message, client_address)

        except Exception as e:
            print(f"An error occurred: {e}")
            break

    # Closing the socket
sock.close()

