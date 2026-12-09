import socket
import struct

# Header layout (5 bytes): 1 byte message type + 4 bytes payload length.
# "!" = network byte order (big-endian), no padding
# "B" = unsigned char (type), "I" = unsigned int (length)
HEADER_FORMAT = "!BI"
MESSAGE_TYPE_TEXT = 1

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 9001))

message = input("Enter a message to send: ")

# First message
# The length in the header is the length of the BYTES, not of the text
message1 = (message + "1").encode("utf-8")
header1 = struct.pack(HEADER_FORMAT, MESSAGE_TYPE_TEXT, len(message1))
client_socket.sendall(header1 + message1)

# Second message
message2 = (message + "2").encode("utf-8")
header2 = struct.pack(HEADER_FORMAT, MESSAGE_TYPE_TEXT, len(message2))
client_socket.sendall(header2 + message2)


client_socket.close()
