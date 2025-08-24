import socket
import os

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = "127.0.0.1"
port = 12345
address = (ip, port)

server_socket.bind(address)
server_socket.listen(5)

print("Server listening on", address)

server_files = []

while True:
    client_socket, client_address = server_socket.accept()
    print(f"Client connected: {client_address}")

    while True:
        command = client_socket.recv(1024).decode("utf-8")
        # if not command:
        #     break

        if command == "UPLOAD":
            fileName = client_socket.recv(1024).decode("utf-8")
            print("Server received file:", fileName)

            fileName=os.path.join("Project-2",fileName)
            file = open(fileName, "w")
            client_socket.send("Server received file successfully".encode())

            data = client_socket.recv(4096).decode()
            print("File data received.")
            file.write(data)
            client_socket.send("File data received.".encode())

            file.close()

            if fileName not in server_files:
                server_files.append(fileName)

        elif command == "DELETE":
            fileName = client_socket.recv(1024).decode("utf-8")
            print("Delete request for file:", fileName)

            fileName=os.path.join("Project-2",fileName)
            if os.path.exists(fileName):
                os.remove(fileName)
                client_socket.send(f"File '{fileName}' deleted successfully.".encode())
                print(f"Deleted {fileName}")

                if fileName in server_files:
                    server_files.remove(fileName)
            else:
                client_socket.send(f"ERROR: File '{fileName}' not found.".encode())

        elif command == "DOWNLOAD":
            fileName = client_socket.recv(1024).decode("utf-8")
            print("Download request for file:", fileName)

            fileName=os.path.join("Project-2",fileName)
            if os.path.exists(fileName):
                with open(fileName, "r") as file:
                    data = file.read()
                    client_socket.send(data.encode())
                print(f"Sent file: {fileName}")
            else:
                client_socket.send(f"ERROR: File '{fileName}' not found.".encode())

        elif command == "LIST":
            if server_files:
                file_list = "\n".join(server_files)
                client_socket.send(file_list.encode())
            else:
                client_socket.send("No files on server.".encode())

        elif command == "EXIT":
            print(f"Client {client_address} disconnected.")
            break

    client_socket.close()
