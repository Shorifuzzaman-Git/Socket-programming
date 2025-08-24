import socket
import os

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = "127.0.0.1"
port = 12345
address = (ip, port)
client_socket.connect(address)

print("Connected to server", address)

while True:
    choice = input("\nEnter command (UPLOAD/DELETE/DOWNLOAD/LIST/EXIT): ").strip().upper()

    if choice == "UPLOAD":
        client_socket.send("UPLOAD".encode("utf-8"))

        filename = input("Enter file path to upload: ").strip()
        if not os.path.exists(filename):
            print("File not found.")
            continue

        with open(filename, "r") as file:
            data = file.read()

        client_socket.send(os.path.basename(filename).encode("utf-8"))
        msg = client_socket.recv(1024).decode()
        print(msg)

        client_socket.send(data.encode())
        msg = client_socket.recv(1024).decode()
        print(msg)

    elif choice == "DELETE":
        client_socket.send("DELETE".encode("utf-8"))
        filename = input("Enter filename to delete on server: ")
        client_socket.send(filename.encode("utf-8"))
        
        msg = client_socket.recv(1024).decode()
        print(msg)

    elif choice == "DOWNLOAD":
        client_socket.send("DOWNLOAD".encode("utf-8"))
        filename = input("Enter filename to download from server: ")

        
        client_socket.send(filename.encode("utf-8"))

        data = client_socket.recv(4096).decode()
        filename=os.path.join(filename)
        
        if data.startswith("ERROR:"):
            print(data)
        else:
            with open("downloaded_" + filename, "w") as file:
                file.write(data)
            print(f"File '{filename}' downloaded successfully as 'downloaded_{filename}'.")

    elif choice == "LIST":
        client_socket.send("LIST".encode("utf-8"))
        data = client_socket.recv(4096).decode()
        print("Files on server:\n" + data)
    
    elif choice == "EXIT":
        client_socket.send("EXIT".encode("utf-8"))
        print("Disconnected from server.")
        break

    else:
        print("Invalid command. Try again.")
        continue

client_socket.close()
