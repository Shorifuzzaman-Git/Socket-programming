import socket
import threading

def receive_msg(client_socket):
    while True:
        try:
            msg=client_socket.recv(1024).decode()
            if not msg:
                break
            print("\nServer:",msg)
        except:
            break


def send_msg(client_socket):
    while True:
        try:
            msg=input("")
            client_socket.send(msg.encode())
        except:
            break


client_socket= socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1",12346))

threading.Thread(target=receive_msg,args=(client_socket,)).start()
threading.Thread(target=send_msg,args=(client_socket,)).start()