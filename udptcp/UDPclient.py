from socket import *

serverName = 'localhost'  # or your local IP if testing on another device
serverPort = 13000

clientSocket = socket(AF_INET, SOCK_DGRAM)

message = input('Input lowercase sentence: ')
clientSocket.sendto(message.encode(), (serverName, serverPort))

modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
print('From Server:', modifiedMessage.decode())

print("Programmer name: Lucas Myers")
clientSocket.close()
