# TCP socket server: sends the patient report (mytext.txt) to each client.
import socket
from pathlib import Path

HOST = "127.0.0.1"
PORT = 60000
FILE_NAME = Path(__file__).with_name("mytext.txt")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"Hospital server listening on {HOST}:{PORT}")

    while True:
        connection, address = server.accept()
        with connection:
            print("Got connection from", address)
            request = connection.recv(1024)
            print("Server received:", request.decode(errors="replace"))
            connection.sendall(FILE_NAME.read_bytes())
            connection.sendall(b"\n-> Thank you for visiting City Hospital")
            print("Report sent")
