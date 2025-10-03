import socket
import os

DATABASE_FILE = 'students.txt'

def load_students():
    students = []
    if os.path.exists(DATABASE_FILE):
        try:
            with open(DATABASE_FILE, 'r') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        students.append(line)
        except:
            pass
    return students

def save_students(students):
 
    try:
        with open(DATABASE_FILE, 'w') as file:
            for student in students:
                file.write(student + '\n')
    except:
        pass    

def print_all_students():
    students = load_students()
    print("\n" + "=====================================================================")
    print("STUDENTS IN DATABASE:")
    print("============================================================================")
    if not students:
        print("No students currently checked in.")
    else:
        for i, student in enumerate(students, 1):
            print(f"{i}. {student}")
    print("=====================================================================" + "\n")

def validate_format(message):
    parts = message.split('-')
    if len(parts) != 3:
        return False, None, None
   
    yy, aaaa, action = parts
   
    if len(yy) != 2 or not yy.isdigit():
        return False, None, None
   
    if len(aaaa) != 4 or not aaaa.isdigit():
        return False, None, None
   
    if action.upper() not in ['CI', 'CO']:
        return False, None, None
   
    roll_number = f"{yy}-{aaaa}"
    return True, roll_number, action.upper()

def process_checkin(roll_number):
    students = load_students()
   
    if roll_number in students:
        return "You are already here."
   
    students.append(roll_number)
    save_students(students)
   
    return f"Welcome Student {roll_number}"

def process_checkout(roll_number):
    students = load_students()
   
    if roll_number not in students:
        return "You didn't check in today. Contact System Administrator."
   
    students.remove(roll_number)
    save_students(students)
   
    return f"Good Bye Student {roll_number}! Have a nice day."

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ('127.0.0.1', 2000)
sock.bind(server_address)

print("Check-in/Check-out UDP Server Started")
print("Socket created and bound to 127.0.0.1:2000")
print("Listening for messages...")
print("Format: YY-AAAA-CI (check in) or YY-AAAA-CO (check out)")
print("Press Ctrl+C to stop\n")

try:
    while True:
        client_message, client_address = sock.recvfrom(2000)
        message = client_message.decode().strip()
       
        print(f"Received from {client_address[0]}:{client_address[1]} -> {message}")

        is_valid, roll_number, action = validate_format(message)
       
        if not is_valid:
            response = "Invalid message format. Use: YY-AAAA-CI or YY-AAAA-CO"
        elif action == 'CI':
            response = process_checkin(roll_number)
        elif action == 'CO':
            response = process_checkout(roll_number)
        else:
            response = "Invalid action"

        sock.sendto(response.encode(), client_address)
        print(f"Response sent -> {response}")
       
        print_all_students()

except KeyboardInterrupt:
    print("\nServer shutting down...")
except Exception as e:
    print(f"Error: {e}")
finally:
    sock.close()
    print("Server closed.")