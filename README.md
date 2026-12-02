# 3c. CREATION FOR FILE TRANSFER USING TCP SOCKETS

## AIM

To write a Python program for creating File Transfer using TCP Sockets.

## ALGORITHM

1. Import the necessary Python modules.
2. Create a socket connection using the socket module.
3. Send a message to the server from the client.
4. Open the file on the server and read the file contents in byte format.
5. Send the file data from the server to the client.
6. Receive the file data at the client and write the content into a new file.
7. Display the successful file transfer message.

## PROGRAM

### SERVER PROGRAM

```python
import socket

port = 12345

s = socket.socket()
host = socket.gethostname()

s.bind((host, port))
s.listen(5)

while True:
    conn, addr = s.accept()

    data = conn.recv(1024)
    print('Server received', repr(data))

    filename = 'mytext.txt'
    f = open(filename, 'rb')

    l = f.read(1024)

    while l:
        conn.send(l)
        print('Sent', repr(l))
        l = f.read(1024)

    f.close()

    print('Done sending')
    conn.send("Thank you for connecting".encode())

    conn.close()
```

### CLIENT PROGRAM

```python
import socket

s = socket.socket()
host = socket.gethostname()
port = 12345

s.connect((host, port))

s.send(b'Hello, server!')

with open('received_file.txt', 'wb') as f:
    while True:
        print('Receiving data...')

        data = s.recv(1024)

        print('Data =', repr(data))

        if not data:
            break

        f.write(data)

print('Successfully received the file')

s.close()

print('Connection closed')
```

### FILE TRANSFER

The file `mytext.txt` is present on the server side and its contents are transferred through the TCP socket and saved as `received_file.txt` on the client side.

## OUTPUT
![alt text](<Screenshot 2026-12-02 104048.png>)

## RESULT

Thus, the Python program for creating File Transfer using TCP Sockets was successfully created and executed.