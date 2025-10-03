import socket
import pickle
    # Create a UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ('127.0.0.1', 2000)

try:
        # Get input from the user
        r = input("Enter rows: ")
        c= input("Enter columns: ")
        matrixA=[]
        for i in range(int(r)):
            row=[]
            for j in range(int(c)):
                row.append(int(input(f"Enter element of row {i+1} column {j+1}: ")))
            matrixA.append(row)

        r = input("Enter rows: ")
        c= input("Enter columns: ")
        matrixB=[]
        for i in range(int(r)):
            row=[]
            for j in range(int(c)):
                row.append(int(input(f"Enter element of row {i+1} column {j+1}: ")))
            matrixB.append(row)

        client_message=pickle.dumps((matrixA,matrixB))
        # Send the message to the server
        sock.sendto(client_message, server_address)

        # Receive the response from the server
        server_message, _ = sock.recvfrom(2000)
        print(f"Server Message: {server_message.decode()}")

except Exception as e:
        print(f"An error occurred: {e}")
    
finally:
        # Close the socket
        sock.close()
