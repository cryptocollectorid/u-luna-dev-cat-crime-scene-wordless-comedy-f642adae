# Wordless comedy: a proud black cat presents an overturned flowerpot,
# soil everywhere, paw prints leading straight to the culprit. No text.
INK = (52, 44, 48)
def draw():
    vgrad(0, 700, (216, 238, 224), (196, 226, 204))           # mint wall
    # round window with sun
    circle(845, 175, 118, (255, 250, 238))
    circle(845, 175, 102, (190, 226, 238))
    circle(800, 135, 34, (255, 205, 84))
    ellipse(880, 215, 62, 22, (255,255,255))
    line(845, 73, 845, 277, 10, (255, 250, 238)); line(743, 175, 947, 175, 10, (255, 250, 238))
    poly([(760,240),(930,240),(1024,700),(640,700)], (255, 236, 170, 70))  # sunbeam
    # hanging plant left
    line(130, 0, 130, 110, 6, INK)
    poly_o([(78,110),(182,110),(165,185),(95,185)], (205, 105, 70), INK, 6)
    for dx, dy, a in ((-52,8,-40),(-26,-26,-18),(0,-36,0),(28,-24,18),(54,10,42)):
        rellipse(130+dx, 108+dy, 19, 42, a, (86, 160, 92))
    # floor
    rect(0, 700, 1024, 1024, (222, 184, 138))
    rect(0, 700, 1024, 726, (236, 200, 156))
    for yy in (800, 900):
        line(0, yy, 1024, yy, 5, (198, 158, 110))
    ellipse(512, 905, 430, 105, (240, 205, 170))              # rug
    ellipse(512, 905, 360, 82, (246, 218, 188))
    shadow(330, 940, 215, 38); shadow(745, 915, 230, 40)
    # ---- soil spill + overturned flowerpot (right) ----
    poly([(560,905),(640,845),(770,838),(870,875),(880,925),(760,955),(615,950)],
         (96, 66, 44))
    poly([(625,900),(705,862),(800,872),(790,918),(670,928)], (120, 86, 56))
    for x, y, r in ((545,935,15),(905,945,13),(720,972,11),(650,838,9),(835,845,8)):
        ellipse(x, y, r, r*0.55, (96, 66, 44))
    # pot on its side, mouth facing left toward the soil
    poly_o([(700,745),(865,712),(905,855),(742,892)], (205, 105, 70), INK, 7)
    poly([(700,745),(865,712),(878,758),(714,792)], (228, 138, 96))
    rellipse(718, 818, 30, 76, 13, (176, 84, 54))             # rim
    rellipse(718, 818, 19, 60, 13, (96, 66, 44))              # soil in mouth
    poly_o([(600,880),(648,862),(655,905),(612,918)], (205, 105, 70), INK, 5)  # shard
    # the plant, sprawled dramatically
    bez((705,800),(645,745),(600,780),(552,728), 13, (70, 140, 80))
    for x, y, a in ((640,752,-35),(585,782,25),(545,748,-20),(660,800,40)):
        rellipse(x, y, 17, 40, a, (86, 160, 92))
        rellipse(x, y, 9, 26, a, (120, 190, 120))
    for i in range(6):                                        # pink flower
        a = math.radians(i*60)
        circle(545+30*math.cos(a), 722+30*math.sin(a), 24, (244, 150, 180))
    circle(545, 722, 19, (255, 205, 84))
    # paw-print trail in soil, from pot straight to the cat
    for x, y, a in ((575,925,-18),(495,955,14),(420,928,-12)):
        rellipse(x, y, 19, 15, a, (96, 66, 44))
        for dx, dy in ((-22,-15),(-8,-22),(8,-22),(22,-15)):
            circle(x+dx, y+dy, 8, (96, 66, 44))
    # ---- the culprit: black cat, sitting tall, deeply proud ----
    BLACK, SOFT, CREAM = (62, 58, 70), (88, 82, 98), (250, 246, 238)
    bez((175,880),(80,820),(95,660),(175,610), 46, BLACK)     # tail held high
    circle(182, 602, 27, BLACK)
    ell_o(330, 705, 175, 232, BLACK, INK, 7)                  # body, chest out
    ellipse(330, 720, 102, 172, CREAM)                        # cream chest/belly
    # raised presenting paw toward the pot
    bez((455,660),(540,620),(575,565),(600,520), 54, BLACK)
    ell_o(606, 508, 44, 40, CREAM, INK, 6)
    for dx, dy in ((-24,-26),(0,-34),(24,-26)):
        circle(606+dx, 508+dy, 12, CREAM)
        circle(606+dx, 508+dy, 6, (244, 170, 180))
    ellipse(606, 514, 17, 13, (244, 170, 180))                # paw pad
    # grounded front leg + paws, one dusty with soil
    rrect_o(262, 770, 325, 925, 28, BLACK, INK, 6)
    ell_o(293, 932, 47, 25, CREAM, INK, 6)
    ell_o(425, 932, 52, 25, CREAM, INK, 6)
    ellipse(452, 922, 19, 11, (96, 66, 44))                   # soil on paw
    for dx in (-16, 0, 16):
        line(293+dx, 920, 293+dx, 940, 5, SOFT)
    # ears + head
    poly_o([(212,332),(232,188),(322,272)], BLACK, INK, 7)
    poly_o([(448,332),(428,188),(338,272)], BLACK, INK, 7)
    poly([(236,302),(246,224),(296,270)], (244, 170, 180))
    poly([(424,302),(414,224),(364,270)], (244, 170, 180))
    ell_o(330, 418, 168, 154, BLACK, INK, 7)
    ellipse(330, 482, 98, 74, CREAM)                          # muzzle
    # smug half-lidded green eyes, looking at viewer
    for cx in (268, 392):
        ell_o(cx, 410, 38, 42, (255,255,255), INK, 5)
        circle(cx, 418, 25, (86, 184, 110))
        circle(cx, 418, 12, (26, 26, 30))
        circle(cx-8, 408, 8, (255,255,255))
        arc(cx, 398, 42, 40, 180, 360, 30, BLACK)             # heavy proud lids
        line(cx-42, 398, cx+42, 398, 7, INK)
    poly([(314,464),(346,464),(330,484)], (232, 120, 140))    # nose
    arc(330, 492, 34, 24, 20, 160, 7, INK)                    # satisfied smile
    ellipse(222, 482, 29, 16, (246, 170, 180, 150))
    ellipse(438, 482, 29, 16, (246, 170, 180, 150))
    for s in (-1, 1):                                         # whiskers
        for dy, tilt in ((-14,-16),(2,0),(18,16)):
            line(330+s*66, 474+dy, 330+s*180, 474+dy+tilt, 5, (255,255,255))
    # gold medal of achievement (blank disc, no lettering)
    line(282, 560, 330, 628, 16, (216, 72, 72))
    line(378, 560, 330, 628, 16, (216, 72, 72))
    circle(330, 652, 34, (255, 196, 64)); circle(330, 652, 25, (255, 220, 110))
    heart(330, 650, 20, (240, 170, 60))
    # butterflies
    for x, y, c in ((105,520,(240,170,70)),(920,470,(150,180,240))):
        rellipse(x-20, y-12, 22, 14, -30, c); rellipse(x+20, y-12, 22, 14, 30, c)
        rellipse(x-17, y+14, 17, 11, 25, c); rellipse(x+17, y+14, 17, 11, -25, c)
        line(x, y-20, x, y+24, 8, INK)

import math, os, struct, zlib

W = 1024
SS = 2
S = W * SS
buf = bytearray(S * S * 3)

def _span(y, x0, x1, c):
    if y < 0 or y >= S: return
    x0 = max(0, int(x0)); x1 = min(S - 1, int(x1))
    if x1 < x0: return
    i = (y * S + x0) * 3
    n = x1 - x0 + 1
    if len(c) == 3:
        buf[i:i + n * 3] = bytes(c) * n
    else:
        a = c[3] / 255.0; ia = 1 - a
        for k in range(n):
            j = i + k * 3
            buf[j] = int(c[0] * a + buf[j] * ia)
            buf[j+1] = int(c[1] * a + buf[j+1] * ia)
            buf[j+2] = int(c[2] * a + buf[j+2] * ia)

def rect(x0, y0, x1, y1, c):
    for y in range(int(y0*SS), int(y1*SS)+1):
        _span(y, x0*SS, x1*SS, c)

def vgrad(y0, y1, c0, c1):
    for yy in range(int(y0), int(y1)+1):
        t = (yy - y0) / max(1, (y1 - y0))
        c = tuple(int(c0[i] + (c1[i]-c0[i]) * t) for i in range(3))
        rect(0, yy, W, yy+1, c)

def ellipse(cx, cy, rx, ry, c):
    y0, y1 = int((cy-ry)*SS), int((cy+ry)*SS)
    for y in range(y0, y1+1):
        dy = (y/SS - cy) / ry
        if abs(dy) >= 1: continue
        dx = rx * math.sqrt(1 - dy*dy)
        _span(y, (cx-dx)*SS, (cx+dx)*SS, c)

def circle(cx, cy, r, c): ellipse(cx, cy, r, r, c)

def poly(pts, c):
    p = [(x*SS, y*SS) for x, y in pts]
    ys = [q[1] for q in p]
    for y in range(int(min(ys)), int(max(ys))+1):
        xs = []
        for i in range(len(p)):
            x1, y1 = p[i]; x2, y2 = p[(i+1) % len(p)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs)-1, 2):
            _span(y, xs[i], xs[i+1], c)

def rellipse(cx, cy, rx, ry, deg, c, n=56):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    pts = []
    for i in range(n):
        t = 2*math.pi*i/n
        ex, ey = rx*math.cos(t), ry*math.sin(t)
        pts.append((cx + ex*ca - ey*sa, cy + ex*sa + ey*ca))
    poly(pts, c)

def rrect(x0, y0, x1, y1, r, c):
    rect(x0+r, y0, x1-r, y1, c); rect(x0, y0+r, x1, y1-r, c)
    for cx, cy in ((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):
        circle(cx, cy, r, c)

def line(x1, y1, x2, y2, w, c):
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy/L*w/2, dx/L*w/2
    poly([(x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny)], c)
    circle(x1, y1, w/2, c); circle(x2, y2, w/2, c)

def path(pts, w, c):
    for i in range(len(pts)-1):
        line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], w, c)

def bez(p0, p1, p2, p3, w, c, n=28):
    pts = []
    for i in range(n+1):
        t = i/n; u = 1-t
        pts.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                    u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    path(pts, w, c)

def arc(cx, cy, rx, ry, a0, a1, w, c, n=32):
    pts = [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),
            cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    path(pts, w, c)

def ell_o(cx, cy, rx, ry, c, oc, o=7):
    ellipse(cx, cy, rx+o, ry+o, oc); ellipse(cx, cy, rx, ry, c)

def poly_o(pts, c, oc, o=7):
    cx = sum(p[0] for p in pts)/len(pts); cy = sum(p[1] for p in pts)/len(pts)
    big = []
    for x, y in pts:
        dx, dy = x-cx, y-cy; L = math.hypot(dx, dy) or 1
        big.append((x+dx/L*o, y+dy/L*o))
    poly(big, oc); poly(pts, c)

def rrect_o(x0, y0, x1, y1, r, c, oc, o=7):
    rrect(x0-o, y0-o, x1+o, y1+o, r+o, oc); rrect(x0, y0, x1, y1, r, c)

def heart(cx, cy, s, c):
    pts = []
    for i in range(48):
        t = 2*math.pi*i/48
        x = 16*math.sin(t)**3
        y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((cx + x*s/16, cy - y*s/16))
    poly(pts, c)

def shadow(cx, cy, rx, ry):
    ellipse(cx, cy, rx, ry, (60, 40, 30, 70))

def save(path):
    raw = bytearray()
    for y in range(W):
        raw.append(0)
        r0 = (2*y)*S*3; r1 = (2*y+1)*S*3
        for x in range(W):
            i0 = r0 + 6*x; i1 = r1 + 6*x
            raw.append((buf[i0]+buf[i0+3]+buf[i1]+buf[i1+3])//4)
            raw.append((buf[i0+1]+buf[i0+4]+buf[i1+1]+buf[i1+4])//4)
            raw.append((buf[i0+2]+buf[i0+5]+buf[i1+2]+buf[i1+5])//4)
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f: f.write(png)

def main():
    draw()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    save(os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
