#!/usr/bin/env python3
"""
Minimal TrueType outline reader (no dependencies).

Enough to turn a string into SVG path data: cmap format 4, loca/glyf simple
glyphs, hmtx advances. Composite glyphs are skipped; the wordmark only uses
Latin capitals.
"""
import struct


class TTF:
    def __init__(self, path):
        self.buf = open(path, "rb").read()
        b = self.buf
        num_tables = struct.unpack(">H", b[4:6])[0]
        self.tables = {}
        for i in range(num_tables):
            off = 12 + i * 16
            tag = b[off:off + 4].decode("latin-1")
            start, length = struct.unpack(">II", b[off + 8:off + 16])
            self.tables[tag] = (start, length)

        head = self.tables["head"][0]
        self.units_per_em = struct.unpack(">H", b[head + 18:head + 20])[0]
        self.loca_format = struct.unpack(">h", b[head + 50:head + 52])[0]

        maxp = self.tables["maxp"][0]
        self.num_glyphs = struct.unpack(">H", b[maxp + 4:maxp + 6])[0]

        hhea = self.tables["hhea"][0]
        self.num_hmetrics = struct.unpack(">H", b[hhea + 34:hhea + 36])[0]

        self.loca = self._read_loca()
        self.cmap = self._read_cmap()
        self.advances = self._read_hmtx()

    # -- table readers -----------------------------------------------------
    def _read_loca(self):
        start, _ = self.tables["loca"]
        n = self.num_glyphs + 1
        if self.loca_format == 0:
            raw = struct.unpack(">%dH" % n, self.buf[start:start + 2 * n])
            return [v * 2 for v in raw]
        return list(struct.unpack(">%dI" % n, self.buf[start:start + 4 * n]))

    def _read_cmap(self):
        start, _ = self.tables["cmap"]
        n = struct.unpack(">H", self.buf[start + 2:start + 4])[0]
        best = None
        for i in range(n):
            p = start + 4 + i * 8
            pid, eid, off = struct.unpack(">HHI", self.buf[p:p + 8])
            fmt = struct.unpack(">H", self.buf[start + off:start + off + 2])[0]
            if fmt == 4 and (pid, eid) in ((3, 1), (3, 10), (0, 3)):
                best = start + off
        if best is None:
            raise ValueError("no format-4 cmap")
        return self._parse_cmap4(best)

    def _parse_cmap4(self, p):
        seg_x2 = struct.unpack(">H", self.buf[p + 6:p + 8])[0]
        seg = seg_x2 // 2
        ends = struct.unpack(">%dH" % seg, self.buf[p + 14:p + 14 + seg_x2])
        starts = struct.unpack(">%dH" % seg, self.buf[p + 16 + seg_x2:p + 16 + 2 * seg_x2])
        deltas = struct.unpack(">%dh" % seg, self.buf[p + 16 + 2 * seg_x2:p + 16 + 3 * seg_x2])
        ro_pos = p + 16 + 3 * seg_x2
        ros = struct.unpack(">%dH" % seg, self.buf[ro_pos:ro_pos + seg_x2])

        def lookup(c):
            for i in range(seg):
                if starts[i] <= c <= ends[i]:
                    if ros[i] == 0:
                        return (c + deltas[i]) & 0xFFFF
                    addr = ro_pos + 2 * i + ros[i] + 2 * (c - starts[i])
                    gid = struct.unpack(">H", self.buf[addr:addr + 2])[0]
                    return (gid + deltas[i]) & 0xFFFF if gid else 0
            return 0
        return lookup

    def _read_hmtx(self):
        start, _ = self.tables["hmtx"]
        return [struct.unpack(">H", self.buf[start + 4 * i:start + 4 * i + 2])[0]
                for i in range(self.num_hmetrics)]

    def advance(self, ch):
        gid = self.cmap(ord(ch))
        return self.advances[min(gid, len(self.advances) - 1)]

    # -- glyph outlines ----------------------------------------------------
    def _contours(self, gid, depth=0):
        start = self.tables["glyf"][0]
        g0, g1 = self.loca[gid], self.loca[gid + 1]
        if g1 <= g0:
            return []
        d = self.buf[start + g0:start + g1]
        nc = struct.unpack(">h", d[0:2])[0]
        if nc < 0:
            return self._composite_contours(d, depth)
        ends = struct.unpack(">%dH" % nc, d[10:10 + 2 * nc])
        pos = 10 + 2 * nc
        ilen = struct.unpack(">H", d[pos:pos + 2])[0]
        pos += 2 + ilen

        npts = ends[-1] + 1 if ends else 0
        flags = []
        while len(flags) < npts:
            f = d[pos]
            pos += 1
            flags.append(f)
            if f & 0x08:
                flags.extend([f] * d[pos])
                pos += 1

        xs = []
        v = 0
        for f in flags:
            if f & 0x02:
                dx = d[pos]
                pos += 1
                v += dx if f & 0x10 else -dx
            elif not f & 0x10:
                v += struct.unpack(">h", d[pos:pos + 2])[0]
                pos += 2
            xs.append(v)

        ys = []
        v = 0
        for f in flags:
            if f & 0x04:
                dy = d[pos]
                pos += 1
                v += dy if f & 0x20 else -dy
            elif not f & 0x20:
                v += struct.unpack(">h", d[pos:pos + 2])[0]
                pos += 2
            ys.append(v)

        out = []
        s = 0
        for e in ends:
            out.append([(xs[i], ys[i], bool(flags[i] & 1)) for i in range(s, e + 1)])
            s = e + 1
        return out

    def _composite_contours(self, d, depth=0):
        """Expand a composite glyph (flags 0x0001/0x0002/0x0008/0x0040/0x0080/0x0020)."""
        if depth > 8:
            return []
        pos = 10
        out = []
        while True:
            flags, gid = struct.unpack(">HH", d[pos:pos + 4])
            pos += 4
            if flags & 0x0001:  # ARG_1_AND_2_ARE_WORDS
                if flags & 0x0002:  # signed
                    a1, a2 = struct.unpack(">hh", d[pos:pos + 4])
                else:
                    a1, a2 = struct.unpack(">HH", d[pos:pos + 4])
                pos += 4
            else:
                if flags & 0x0002:
                    a1, a2 = struct.unpack(">bb", d[pos:pos + 2])
                else:
                    a1, a2 = struct.unpack(">BB", d[pos:pos + 2])
                pos += 2
            dx, dy = (a1, a2) if flags & 0x0002 else (0, 0)
            xx, xy, yx, yy = 1.0, 0.0, 0.0, 1.0
            if flags & 0x0008:  # WE_HAVE_A_SCALE
                s = struct.unpack(">h", d[pos:pos + 2])[0] / 16384.0
                pos += 2
                xx = yy = s
            elif flags & 0x0040:  # X_AND_Y_SCALE
                sx, sy = struct.unpack(">hh", d[pos:pos + 4])
                pos += 4
                xx, yy = sx / 16384.0, sy / 16384.0
            elif flags & 0x0080:  # TWO_BY_TWO
                a, b, c, e = struct.unpack(">hhhh", d[pos:pos + 8])
                pos += 8
                xx, xy, yx, yy = a / 16384.0, b / 16384.0, c / 16384.0, e / 16384.0
            for pts in self._contours(gid, depth + 1):
                out.append([(xx * x + yx * y + dx, xy * x + yy * y + dy, on)
                            for (x, y, on) in pts])
            if not flags & 0x0020:  # MORE_COMPONENTS
                break
        return out

    def glyph_path(self, ch):
        """SVG path data for one glyph, y already flipped (y-down)."""
        gid = self.cmap(ord(ch))
        cmds = []
        for pts in self._contours(gid):
            if not pts:
                continue
            # rotate so the contour starts on an on-curve point
            k = next((i for i, p in enumerate(pts) if p[2]), None)
            if k is None:  # all off-curve: synthesise
                pts = [((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2, True)] + pts
                k = 0
            pts = pts[k:] + pts[:k]
            cmds.append("M %.1f %.1f" % (pts[0][0], -pts[0][1]))
            i = 1
            n = len(pts)
            while i <= n:
                p = pts[i % n]
                if p[2]:
                    cmds.append("L %.1f %.1f" % (p[0], -p[1]))
                    i += 1
                else:
                    nxt = pts[(i + 1) % n]
                    if nxt[2]:
                        cmds.append("Q %.1f %.1f %.1f %.1f" % (p[0], -p[1], nxt[0], -nxt[1]))
                        i += 2
                    else:
                        mx, my = (p[0] + nxt[0]) / 2, (p[1] + nxt[1]) / 2
                        cmds.append("Q %.1f %.1f %.1f %.1f" % (p[0], -p[1], mx, -my))
                        i += 1
            cmds.append("Z")
        return " ".join(cmds)


def word_paths(font_path, text, font_size, tracking_em=0.0, x=0.0, baseline=0.0):
    """Returns (svg path data, total width) for text set with tracking."""
    t = TTF(font_path)
    s = font_size / t.units_per_em
    track = tracking_em * font_size
    parts = []
    cx = x
    for ch in text:
        p = t.glyph_path(ch)
        if p:
            parts.append('<path transform="translate(%.2f %.2f) scale(%.6f %.6f)" d="%s"/>'
                         % (cx, baseline, s, s, p))
        cx += t.advance(ch) * s + track
    return "\n    ".join(parts), cx - track - x


if __name__ == "__main__":
    fp = "/home/ekerin-maverick/.local/share/fonts/inter/InterDisplay-SemiBold.ttf"
    d, w = word_paths(fp, "GATEWAVE", 100)
    print("width:", round(w, 1), "path bytes:", len(d))
    print(d[:300])
