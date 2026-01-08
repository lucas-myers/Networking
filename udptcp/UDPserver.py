from socket import *

serverPort = 13000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))

print("Programmer name: Lucas Myers")
print("UDP Server is ready")

while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode().upper()  # capitalize the message
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)
