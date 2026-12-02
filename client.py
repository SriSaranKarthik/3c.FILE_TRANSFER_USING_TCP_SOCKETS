import socket

s = socket.socket()

host = socket.gethostname()
port = 12345

s.connect((host, port))

s.send(b"Hello, server!")

with open("received_file.txt", "wb") as f:

    while True:
        print("Receiving data...")

        data = s.recv(1024)

        if not data:
            break

        print("Data =", repr(data))

        f.write(data)

print("Successfully received the file")

s.close()

print("Connection closed")