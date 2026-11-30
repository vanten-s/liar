from network import FramedSocket
from frontend import NetworkHandler
import threading

HOST = "127.0.0.1"
PORT = 13371

def modulate_loop(network_handler: NetworkHandler, client: FramedSocket):
    while True:
        message = network_handler.poll()
        if message is None:
            continue

        client.send(message)

def demodulate_loop(network_handler: NetworkHandler, client: FramedSocket):
    while True:
        message = client.recv()
        if message is None:
            continue

        network_handler.pinject(message)


if __name__ != "__main__": exit()

with NetworkHandler() as Net:
    input()
    with FramedSocket.connect(HOST, PORT) as client:
        modulate_thread = threading.Thread(target=modulate_loop, args=(Net, client))
        demodulate_thread = threading.Thread(target=demodulate_loop, args=(Net, client))
        modulate_thread.start()
        demodulate_thread.start()
        
        while modulate_thread.is_alive():
            pass

