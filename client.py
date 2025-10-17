
import socket
import sys

HOST = "127.0.0.1"
PORT = 52817

def run_client():
    global HOST,PORT
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        if len(sys.argv) == 3:
            HOST = sys.argv[1]
            PORT = int(sys.argv[2])
        s.connect((HOST,PORT))
        s.send(input().encode())
        s.close()

if __name__ == "__main__":
    run_client()