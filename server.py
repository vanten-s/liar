import threading

from network import FramedSocket
import backend
HOST = "127.0.0.1"
PORT = 13371

def demod_loop(client: FramedSocket):
    while True:
        client.send(backend.demod_queue.get())

with FramedSocket.listen(HOST, PORT) as server:
    print("Listening...")

    backend.mainloop()
    
    client, address = server.accept()
    with client:
        demod_thread = threading.Thread(target=demod_loop, args=[client])
        demod_thread.start()
        while True:
            data = client.recv()
            if data == None:
                break 

            backend.mod_queue.put(data)


