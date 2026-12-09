import socket
import struct

MESSAGE_TYPE_TEXT = 1
HEADER_FORMAT = "!BI"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)  # 5

def recv_exact(sock, n):
    # recv(n) can return fewer than n bytes, so we keep asking for the missing bytes until we have all n of them.
    data = bytearray()

    while len(data) < n:
        chunk = sock.recv(n - len(data))

        # b"" means the other side closed the connection
        if not chunk:
            if not data:
                return None  # closed cleanly, nothing was half-received

            raise ConnectionError("Connection closed unexpectedly")

        data.extend(chunk)

    return bytes(data)


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(("127.0.0.1", 9001))
server_socket.listen()
print(f"Server is listening on {"127.0.0.1"}:{9001}")
conn, addr = server_socket.accept()
print("Connected by:", addr)

with conn:
    while True:
        # Read the header first (always exactly 5 bytes)
        header = recv_exact(conn, HEADER_SIZE)

        if header is None:
            print("Client disconnected.")
            break

        # The header tells us the type and how long the message is
        message_type, message_length = struct.unpack(HEADER_FORMAT, header)

        if message_type != MESSAGE_TYPE_TEXT:
            raise ValueError("Unknown message type")

        # Now read exactly message_length bytes, no more, no less
        message = recv_exact(conn, message_length)

        if message is None:
            raise ConnectionError("Message is missing")

        # Decode only after we have the whole message
        message = message.decode("utf-8")

        print("Received:", message)


server_socket.close()