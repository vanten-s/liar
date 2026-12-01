from network import FramedSocket, RFframe, RFframe2Bytes
from frontend import NetworkHandler
import threading

HOST = "127.0.0.1"
PORT = 13371

CALLSIGN_SRC = "SA0ABC"
CALLSIGN_DST = "SA1ABC"

def modulate_loop(network_handler: NetworkHandler, client: FramedSocket):
    while True:
        message = network_handler.poll()
        if message is None:
            continue

        client.send(RFframe(CALLSIGN_SRC, CALLSIGN_DST, message))

def demodulate_loop(network_handler: NetworkHandler, client: FramedSocket):
    while True:
        message = client.recv()
        if message is None:
            continue
        src, dst, ethframe = RFframe2Bytes(message)

        print(f"src: {src}, dst: {dst}")
        
        network_handler.pinject(ethframe)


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
