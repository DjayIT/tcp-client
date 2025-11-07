🔒 TCP Client
===========

Overview
--------

This simple TCP client was built to demonstrate proficiency in Python and networking concepts, specifically focusing on socket programming. This is a command-line tool that allows users to connect to a server via TCP (Transmission Control Protocol) and send/receive data. It's an excellent example of implementing secure communication between two systems for cybersecurity students.

Key Features
------------

*   Connects to a specified server & port
*   Sends data to the connected server
*   Receives data from the connected server
*   Supports both IPv4 and IPv6
*   Displays connection statistics (e.g., packets sent, received)

How To Run
----------

1. Ensure you have Python 3.x installed on your system.
2. Clone this repository: `git clone https://github.com/yourusername/tcp-client.git`
3. Navigate into the cloned repo: `cd tcp-client`
4. Run TCP Client: `python TCPClient.py <server_ip> <port_number>`

Example usage:
```
python TCPClient.py 192.168.0.1 12345
```

Skills Demonstrated
-------------------

*   Familiarity with Python 3.x
*   Understanding of socket programming & network protocols (TCP)
*   Proficiency in creating and handling connections with remote servers
*   Ability to send and receive data securely

Folder Structure
----------------
```lua
.
├── .gitignore
└── TCPClient.py
```

*   `.gitignore` - Git ignore file
*   `TCPClient.py` - The main Python script which implements the TCP client functionality