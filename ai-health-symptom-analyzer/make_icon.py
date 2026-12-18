import zlib, struct

def make_png(filename, size):
    raw = b""
    for y in range(size):
        raw += b"\x00"
        for x in range(size):
            in_v = (size * 0.42 <= x <= size * 0.58) and (size * 0.22 <= y <= size * 0.78)
            in_h = (size * 0.22 <= x <= size * 0.78) and (size * 0.42 <= y <= size * 0.58)
            raw += b"\x38\xbd\xf8\xff" if (in_v or in_h) else b"\x0f\x17\x2a\xff"
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data))
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack("!IIBBBBB", size, size, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")
    with open(filename, "wb") as f:
        f.write(png)

make_png("static/icon-192.png", 192)
make_png("static/icon-512.png", 512)
print("Icons generated successfully!")
