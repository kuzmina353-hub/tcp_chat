import socket

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1', 9000))
    print("Connected to server.")

    while True:
        message = input("Enter your message: ")

        client.send(message.encode('utf-8'))

        if message.lower() == 'exit':
            print("Break connection.")
            break

    client.close()


if __name__ == "__main__":
    start_client()
