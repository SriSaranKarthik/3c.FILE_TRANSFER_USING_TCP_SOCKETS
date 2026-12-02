import socket

port = 12345

s = socket.socket()
host = socket.gethostname()

s.bind((host, port))
s.listen(5)

print("Server waiting for client...")

while True:
    conn, addr = s.accept()

    data = conn.recv(1024)
    print("Server received", repr(data))

    filename = "mytext.txt"

    with open(filename, "rb") as f:
        while True:
            l = f.read(1024)

            if not l:
                break

            conn.sendall(l)

            print("Sent", repr(l))

    print("Done sending")

    conn.shutdown(socket.SHUT_WR)
    conn.close()