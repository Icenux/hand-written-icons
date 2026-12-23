"""Small helpers for the PNG files from rsvg-convert, so that the build needs no imaging library.

read_rgba(data)      pixels of an 8-bit RGBA PNG as a list of (r, g, b, a)
ico(pngs)            Windows icon (favicon.ico) from {size: PNG data}
paste(ctx, data, …)  draws a PNG magnified without smoothing into a cairo context (previews only)
"""
import io
import struct
import zlib


def read_rgba(data):
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    pos, idat = 8, b""
    while pos < len(data):
        size, kind = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + size]
        if kind == b"IHDR":
            width, height, *fmt = struct.unpack(">IIBBBBB", chunk)
            assert fmt == [8, 6, 0, 0, 0], "only 8-bit RGBA without interlacing"
        elif kind == b"IDAT":
            idat += chunk
        pos += size + 12
    raw, stride = zlib.decompress(idat), width * 4
    pixels, prev = [], bytearray(stride)
    for y in range(height):
        start = y * (stride + 1)
        kind, row = raw[start], bytearray(raw[start + 1:start + 1 + stride])
        for i in range(stride):
            left = row[i - 4] if i >= 4 else 0
            up = prev[i]
            corner = prev[i - 4] if i >= 4 else 0
            if kind == 1:
                row[i] = (row[i] + left) & 255
            elif kind == 2:
                row[i] = (row[i] + up) & 255
            elif kind == 3:
                row[i] = (row[i] + (left + up) // 2) & 255
            elif kind == 4:  # Paeth: the neighbour closest to left + up - corner
                p = left + up - corner
                row[i] = (row[i] + min((left, up, corner), key=lambda v: abs(p - v))) & 255
        pixels += zip(*[iter(row)] * 4)
        prev = row
    return pixels


def ico(pngs):
    offset = 6 + 16 * len(pngs)
    head, body = struct.pack("<HHH", 0, 1, len(pngs)), b""
    for size, data in sorted(pngs.items()):
        head += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(data), offset + len(body))
        body += data
    return head + body


def paste(ctx, data, x, y, zoom=1):
    import cairo
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(zoom, zoom)
    ctx.set_source_surface(cairo.ImageSurface.create_from_png(io.BytesIO(data)), 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_NEAREST)
    ctx.paint()
    ctx.restore()
