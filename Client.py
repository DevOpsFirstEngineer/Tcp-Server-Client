import socket
address = ("0.0.0.0", 9999)
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Estabishing Connection")
try:
client.connect(address)
client.send(b"Hello from Operating System")
print("Connected")


except ConnectionRefusedError:
print("Connection Refused")


finally:
client.close()

