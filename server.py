import socket
import os

server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ip="127.0.0.1"
port=12345
address=(ip,port)
server_socket.bind(address)

server_socket.listen(5)
print(f"Server listening on {address}")

server_files=[]

while True:
    client_socket,client_address=server_socket.accept()
    print(f"Server is connected to client address: {client_address}")
    
    while True:
        command=client_socket.recv(1024).decode()
        if not command:
            break

        if command == "EXIT":
            print(f"Client {client_address} disconnected.")
            break

        elif command=="UPLOADE":
            # client_socket.send("Uploading file is selected.".encode())

            #Receive file name
            fileName=client_socket.recv(1024).decode()
            client_socket.send(f"Server receive file :{fileName}".encode())
            print("Server received file ",fileName)

            file=open(fileName,"w")

            #Receive file data
            data=client_socket.recv(1024).decode()
            file.write(data)
            client_socket.send("Server received file data.".encode())
            print("File data received.")

            file.close()

            

            #Add to server file list
            if fileName not in server_files:
                server_files.append(fileName)
    
        elif command=="DELETE":
            client_socket.send("Delete file is selected.".encode())

            fileName=client_socket.recv(1024).decode()
            #client_socket.send(f"You want to delete '{fileName}' file".encode())
            print("Delete request file ",fileName)

            if os.path.exists(fileName):
                os.remove(fileName)
                client_socket.send("File is deleted.".encode())
                print("File delete successfully.")

                #Delete file name from server file list
                if fileName in server_files:
                    server_files.remove(fileName)
        
            else:
                client_socket.send(f"ERROR: File '{fileName}' not found.".encode())
                print(f"'{fileName}' file not found.")

           
        
        elif command=="DOWNLOADE":
            client_socket.send("Downloade is selected.".encode())

            fileName=client_socket.recv(1024).decode()
            print("Downloade request for file ",fileName)

            if os.path.exists(fileName):
                file=open(fileName,"r")
                data=file.read()
                client_socket.send(data.encode())
                print("Send file ",fileName)

            else:
                client_socket.send(f"Error : Client socket not found {fileName}".encode())
    
        elif command=="LIST":
            client_socket.send("List is selected.".encode())

            if server_files:
                fileList="\n".join(server_files)
                client_socket.send(fileList.encode())
            else:
                client_socket.send("Empty: No files on server.".encode())

    client_socket.close()

