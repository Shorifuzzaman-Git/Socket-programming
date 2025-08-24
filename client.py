import socket
import os

client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ip="127.0.0.1"
port=12345
address=(ip,port)
client_socket.connect(address)

while True:
    choice=input("Choice 'Uploade/Delete/Downloade/List': ").strip().upper()
    
    if choice == "EXIT":
        #send your choice
        client_socket.send("EXIT".encode())
        print("Disconnected from server.")
        break

    if choice=="UPLOADE":
        #Send your choice
        client_socket.send("UPLOADE".encode())
        # msg=client_socket.recv(1024).decode()
        # print(msg)

        fileName="text/test.txt"
        file=open(fileName,"r")
        data=file.read()

        #Send File Name
        client_socket.send(os.path.basename(fileName).encode())
        msg=client_socket.recv(1024).decode()
        print(msg)

        #Send file data
        client_socket.send(data.encode())
        msg=client_socket.recv(1024).decode()
        print(msg)

        file.close()

    elif choice=="DELETE":
        #send your choice
        client_socket.send("DELETE".encode())
        # msg=client_socket.recv(1024).decode()
        # print(msg)

        #File name enter
        fileName=input("Enter file name :")
        client_socket.send(fileName.encode())
        # msg=client_socket.recv(1024).decode()
        # print(msg)

        msg=client_socket.recv(1024).decode()
        print(msg)


    elif choice=="DOWNLOADE":
        #send your choice
        client_socket.send("DOWNLOADE".encode())
        msg=client_socket.recv(1024).decode()
        print(msg)

        #File name enter
        fileName=input("Enter file name to downloade from server :")
        client_socket.send(fileName.encode())
    
        #Receive file data
        data=client_socket.recv(1024).decode()
        if data.startswith("Error :"):
            print(data)
        else:
            file=open("Downloaded_"+fileName,"w")
            file.write(data)
            print(f"{fileName} file downloaded successfully.")

    elif choice=="LIST":
        #send your choice
        client_socket.send("LIST".encode())
        msg=client_socket.recv(1024).decode()
        print(msg)

        getFileList=client_socket.recv(1024).decode()
        if getFileList.startswith("Empty:"):
            print(getFileList)
        else:
            print("File on server :\n",getFileList)

    else:
        print("Invalid command! Choice again.")
    
client_socket.close()


