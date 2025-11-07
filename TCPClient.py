#!/usr/bin/env python3
# Assignment 11 - TCP Client Sending 10 Messages

import socket
import sys

print("Client Application")
print("Connecting to TCP Server on PORT 5555")

PORT = 5555
RECV_BUF = 2048

# 10 Static Messages
myList = [
    "arizona",
    "university",
    "basketball",
    "football",
    "baseball",
    "tennis",
    "college",
    "wildcats",
    "education",
    "networking"
]

try:
    # Create socket
    clientSocket = socket.socket()

    # Get local host
    localHost = socket.gethostname()

    print("\nAttempting Connection to:", localHost, PORT)
    clientSocket.connect((localHost, PORT))
    print("Socket Connected ...\n")

    for word in myList:
        # Send message
        clientSocket.sendall(word.encode("utf-8"))

        # Receive MD5 hash
        buffer = clientSocket.recv(RECV_BUF)
        server_hash = buffer.decode("utf-8", errors="replace").strip()

        print("-----------------------------------")
        print("Original Word :", word)
        print("Server MD5    :", server_hash)

    # Close connection
    clientSocket.close()

except Exception as err:
    sys.exit(err)
