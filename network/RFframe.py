import zlib
import struct

class RFframe:

    def __init__(self, src: str, dst: str, body: bytes):
        header = b'LIAR' + src.encode("utf-8") + dst.encode("utf-8") # 16 bytes
        body_size = len(body).to_bytes(4, byteorder="big") # 4 bytes
        checksum = zlib.crc32(header+body_size+body).to_bytes(4, byteorder="big") # 4 bytes
        
        self.frame = header + body_size + body + checksum

    def __bytes__(self) -> bytes:
        return self.frame

class RFframe2Bytes:

    def __init__(self, frame: bytes):

        magic, src_bytes, dst_bytes, body_size = struct.unpack('!4s6s6sI',frame[:20])
        header = magic+src_bytes+dst_bytes

        if magic != b'LIAR' or len(frame) < 24:
            print("malformed frame")
            return

        body, checksum = struct.unpack(f'!{body_size}sI', frame[20:])

        if zlib.crc32(frame[:-4]) != checksum:
            print("Packet failed checksum!")
            return

        self.src = src_bytes.decode('utf-8')
        self.dst = dst_bytes.decode('utf-8')
        self.body = body
        return

    def __iter__(self):
        yield self.src
        yield self.dst
        yield self.body