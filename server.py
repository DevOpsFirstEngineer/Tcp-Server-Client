import socket
bind_address = ("0.0.0.0", 9999)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(bind_address)
server.listen()


print(f"Listening on port {bind_address}")


clients = []
nickname = []


client, address = server.accept()




def handle(client, address):
  with client:
   print(f"connection by {address}")


   while True:    
    data = client.recv(1024)


    if data.strip() == b"q":
     print("Manually disconnection")
     server.close()
     return
   
    print(data) 


    if not data:
     print("Client disconnected")
     return
handle(client, address)
