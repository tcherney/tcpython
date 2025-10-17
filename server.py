

import base64
import socket
import sys
import threading

HOST = "127.0.0.1"
HOST2 = "192.168.2.32"
PORT = 58627

def handle_client(conn, addr):
    print(f"Connected to {addr}")
    #TODO open file to log everything
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break #maybe no
            #print(f"Recieved from {addr}: {data.decode(encoding = "utf-16")}")
            #base64_bytes = base64.b64decode(data)
            #print(f"Recieved from {addr}: {base64_bytes.decode(encoding = "utf-8")}")
            print(f"Recieved from {addr}: {data}")
    except ConnectionResetError:
        print(f"Client {addr} disconnected")
    finally:
        print(f"Closing connection with {addr}")
        conn.close()


def run_server():
    global HOST,PORT
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        if len(sys.argv) == 3:
            HOST = sys.argv[1]
            PORT = int(sys.argv[2])
        s.bind((HOST2,PORT))
        s.listen()
        print(f"Listening on {HOST2}:{PORT}")

        while True:
            conn, addr = s.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr))
            t.start()

if __name__ == "__main__":
    run_server()