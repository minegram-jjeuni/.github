"""Minegram brand asset generator: iso pixel grass-block logo, pixel wordmark, banners."""
import random, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)

C = dict(
    outline="#1C130B",
    grass_top="#62C23F", grass_top_hi="#7BD655", grass_top_lo="#4FA834",
    grass_l="#4CAE3B", grass_l_lo="#3E9530",
    grass_r="#3A8A2B", grass_r_lo="#2F7323",
    dirt_l="#8C5A2E", dirt_l_lo="#6E4423", dirt_l_hi="#A06A38",
    dirt_r="#6B4322", dirt_r_lo="#533218",
    cream="#FFF2C6", cream_lo="#F1DB9B",
)

# ---------- 16x16 face textures ----------
def drips(seed, n=16):
    r = random.Random(seed)
    base = [3, 4, 3, 5, 4, 3, 4, 6, 4, 3, 5, 4, 3, 4, 5, 3]
    return base if seed == 0 else [max(2, min(6, b + r.choice([-1, 0, 1]))) for b in base]

def face_rects(kind):
    """Return list of (x,y,w,h,color) on a 16x16 grid."""
    rects = []
    if kind == "top":
        rects.append((0, 0, 16, 16, C["grass_top"]))
        r = random.Random(7)
        for _ in range(26):
            x, y = r.randrange(16), r.randrange(16)
            rects.append((x, y, 1, 1, r.choice([C["grass_top_hi"], C["grass_top_lo"]])))
        return rects
    left = kind == "left"
    dirt, dirt_lo = (C["dirt_l"], C["dirt_l_lo"]) if left else (C["dirt_r"], C["dirt_r_lo"])
    grass, grass_lo = (C["grass_l"], C["grass_l_lo"]) if left else (C["grass_r"], C["grass_r_lo"])
    rects.append((0, 0, 16, 16, dirt))
    d = drips(0 if left else 3)
    for x, h in enumerate(d):
        rects.append((x, 0, 1, h, grass))
        rects.append((x, h - 1, 1, 1, grass_lo))
    r = random.Random(11 if left else 13)
    taken = set()
    for _ in range(14):
        x, y = r.randrange(16), r.randrange(7, 16)
        if (x, y) in taken:
            continue
        taken.add((x, y))
        rects.append((x, y, 1, 1, dirt_lo))
        if left and r.random() < 0.4:
            rects.append((x, y - 1, 1, 1, C["dirt_l_hi"]))
    if left:
        # pixel "M" with outline, rows 6..14, cols 2..13
        M = [
            "11....11",
            "111..111",
            "11111111",
            "11.11.11",
            "11....11",
            "11....11",
            "11....11",
        ]
        ox, oy = 4, 7
        cells = {(ox + i, oy + j) for j, row in enumerate(M) for i, ch in enumerate(row) if ch == "1"}
        ring = set()
        for (x, y) in cells:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    p = (x + dx, y + dy)
                    if p not in cells and 0 <= p[0] < 16 and 0 <= p[1] < 16:
                        ring.add(p)
        for (x, y) in ring:
            rects.append((x, y, 1, 1, C["outline"]))
        for (x, y) in cells:
            shade = C["cream_lo"] if (x + 1, y) not in cells or (x, y + 1) not in cells else C["cream"]
            rects.append((x, y, 1, 1, shade))
    return rects

def rects_svg(rects):
    return "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' for x, y, w, h, c in rects
    )

def block(cx, cy, w):
    """Iso grass block. (cx, cy) = centre of the front-top vertex area; w = half width."""
    h = w / 2
    H = w * 1.12
    s = 16.0
    ft = (cx, cy)  # front-top vertex
    L = (cx - w, cy - h)
    R = (cx + w, cy - h)
    T = (cx, cy - 2 * h)
    fb = (cx, cy + H)
    Lb = (L[0], L[1] + H)
    Rb = (R[0], R[1] + H)
    f = lambda v: f"{v:.3f}"
    top = f'<g transform="matrix({f(w/s)} {f(-h/s)} {f(w/s)} {f(h/s)} {f(L[0])} {f(L[1])})">{rects_svg(face_rects("top"))}</g>'
    left = f'<g transform="matrix({f(w/s)} {f(h/s)} 0 {f(H/s)} {f(L[0])} {f(L[1])})">{rects_svg(face_rects("left"))}</g>'
    right = f'<g transform="matrix({f(w/s)} {f(-h/s)} 0 {f(H/s)} {f(ft[0])} {f(ft[1])})">{rects_svg(face_rects("right"))}</g>'
    sw = w * 0.07
    pts = lambda *ps: " ".join(f"{f(x)},{f(y)}" for x, y in ps)
    sil = f'<polygon points="{pts(T, R, Rb, fb, Lb, L)}" fill="none" stroke="{C["outline"]}" stroke-width="{f(sw)}" stroke-linejoin="round"/>'
    edges = (
        f'<polyline points="{pts(L, ft, R)}" fill="none" stroke="{C["outline"]}" stroke-width="{f(sw*0.55)}" stroke-linejoin="round" opacity=".55"/>'
        f'<line x1="{f(ft[0])}" y1="{f(ft[1])}" x2="{f(fb[0])}" y2="{f(fb[1])}" stroke="{C["outline"]}" stroke-width="{f(sw*0.55)}" opacity=".7"/>'
    )
    # soft ground shadow
    shadow = f'<ellipse cx="{f(cx)}" cy="{f(fb[1] + w*0.08)}" rx="{f(w*1.05)}" ry="{f(w*0.16)}" fill="#000" opacity=".18"/>'
    bbox = (L[0] - sw, T[1] - sw, R[0] + sw, fb[1] + sw)
    return shadow + top + left + right + edges + sil, bbox

# ---------- pixel font ----------
FONT = {
    "M": ["1...1", "11.11", "1.1.1", "1.1.1", "1...1", "1...1", "1...1"],
    "I": ["11111", "..1..", "..1..", "..1..", "..1..", "..1..", "11111"],
    "N": ["1...1", "11..1", "1.1.1", "1..11", "1...1", "1...1", "1...1"],
    "E": ["11111", "1....", "1....", "1111.", "1....", "1....", "11111"],
    "G": [".111.", "1...1", "1....", "1.111", "1...1", "1...1", ".111."],
    "R": ["1111.", "1...1", "1...1", "1111.", "1.1..", "1..1.", "1...1"],
    "A": [".111.", "1...1", "1...1", "11111", "1...1", "1...1", "1...1"],
    "F": ["11111", "1....", "1....", "1111.", "1....", "1....", "1...."],
    "O": [".111.", "1...1", "1...1", "1...1", "1...1", "1...1", ".111."],
    "T": ["11111", "..1..", "..1..", "..1..", "..1..", "..1..", "..1.."],
    "D": ["1111.", "1...1", "1...1", "1...1", "1...1", "1...1", "1111."],
    "P": ["1111.", "1...1", "1...1", "1111.", "1....", "1....", "1...."],
    "S": [".1111", "1....", "1....", ".111.", "....1", "....1", "1111."],
    "V": ["1...1", "1...1", "1...1", "1...1", "1...1", ".1.1.", "..1.."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
    "-": ["....", "....", "....", "111.", "....", "....", "...."],
}

def text_width(text, u, gap=1):
    return sum((len(FONT[ch][0]) + gap) * u for ch in text) - gap * u

def pixel_text(text, x, y, u, fill, shadow=None, depth=1, hi=None, gap=1):
    cells = set()
    cx = 0
    for ch in text:
        g = FONT[ch]
        for j, row in enumerate(g):
            for i, b in enumerate(row):
                if b == "1":
                    cells.add((cx + i, j))
        cx += len(g[0]) + gap
    def runs(color_for_row, ox, oy):
        out = []
        for j in range(7):
            xs = sorted(c[0] for c in cells if c[1] == j)
            k = 0
            while k < len(xs):
                s = xs[k]
                while k + 1 < len(xs) and xs[k + 1] == xs[k] + 1:
                    k += 1
                e = xs[k]
                out.append(f'<rect x="{x + ox + s*u:.2f}" y="{y + oy + j*u:.2f}" width="{(e-s+1)*u:.2f}" height="{u+0.6:.2f}" fill="{color_for_row(j)}"/>')
                k += 1
        return out
    parts = []
    if shadow:
        for d in range(depth, 0, -1):
            parts += runs(lambda j: shadow, d * u * 0.5, d * u * 0.5)
    parts += runs(lambda j: hi if (hi and j < 3) else fill, 0, 0)
    return "".join(parts)

# ---------- scenery ----------
def ground(W, Hh, y0, u):
    r = random.Random(5)
    cols = int(W / u) + 1
    parts = [f'<rect x="0" y="{y0}" width="{W}" height="{Hh - y0}" fill="{C["dirt_l"]}"/>']
    for i in range(cols):
        gh = r.choice([2, 2, 3, 3, 4])
        parts.append(f'<rect x="{i*u}" y="{y0}" width="{u+0.5}" height="{gh*u}" fill="{C["grass_l"]}"/>')
        parts.append(f'<rect x="{i*u}" y="{y0 + (gh-1)*u}" width="{u+0.5}" height="{u}" fill="{C["grass_l_lo"]}"/>')
        parts.append(f'<rect x="{i*u}" y="{y0}" width="{u+0.5}" height="{u}" fill="{C["grass_top"]}"/>')
    rows = int((Hh - y0) / u) + 1
    for _ in range(int(cols * rows * 0.12)):
        i, j = r.randrange(cols), r.randrange(5, max(6, rows))
        parts.append(f'<rect x="{i*u}" y="{y0 + j*u}" width="{u}" height="{u}" fill="{r.choice([C["dirt_l_lo"], C["dirt_r"], C["dirt_l_hi"]])}"/>')
    return "".join(parts)

def stars(W, H, n, seed=3):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(0, H)
        s = r.choice([3, 3, 4, 6])
        o = r.choice([0.35, 0.5, 0.8])
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{s}" height="{s}" fill="#FFF6D8" opacity="{o}"/>')
    return "".join(out)

def clouds(W, seed=9, y_max=120, u=10):
    r = random.Random(seed)
    out = []
    for k in range(4):
        x = r.uniform(0, W)
        y = r.uniform(30, y_max)
        w = r.choice([8, 10, 12]) * u
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{u*2}" fill="#FFFFFF" opacity=".06"/>')
        out.append(f'<rect x="{x+u*2:.0f}" y="{y-u:.0f}" width="{w-u*4}" height="{u}" fill="#FFFFFF" opacity=".06"/>')
    return "".join(out)

KFONT = "Apple SD Gothic Neo, AppleSDGothicNeo-Bold, Noto Sans KR, sans-serif"

def svg(W, H, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>\n'

def sky(W, H, rid="sky"):
    return (
        f'<defs><linearGradient id="{rid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#101826"/><stop offset=".65" stop-color="#1D3047"/><stop offset="1" stop-color="#2C4A5E"/>'
        f'</linearGradient></defs><rect width="{W}" height="{H}" fill="url(#{rid})"/>'
    )

def chip(x, y, text, u):
    tw = text_width(text, u)
    pad = u * 3
    return (
        f'<rect x="{x}" y="{y}" width="{tw + pad*2}" height="{7*u + pad*2 - u*2}" fill="{C["grass_r"]}"/>'
        f'<rect x="{x}" y="{y}" width="{tw + pad*2}" height="{u}" fill="{C["grass_top"]}"/>'
        f'<rect x="{x}" y="{y + 7*u + pad*2 - u*3}" width="{tw + pad*2}" height="{u}" fill="{C["grass_r_lo"]}"/>'
        + pixel_text(text, x + pad, y + pad - u, u, "#FFFFFF", shadow=C["grass_r_lo"])
    ), tw + pad * 2

# ---------- outputs ----------
def logo(size=512, bg=None):
    w = size * 0.40
    body, _ = block(size / 2, size * 0.43, w)
    pre = ""
    if bg == "tile":
        pre = (
            f'<defs><radialGradient id="g" cx=".5" cy=".38" r=".75">'
            f'<stop offset="0" stop-color="#2E4B63"/><stop offset="1" stop-color="#101826"/></radialGradient></defs>'
            f'<rect width="{size}" height="{size}" fill="url(#g)"/>' + stars(size, size * 0.6, 14, seed=21)
        )
        body, _ = block(size / 2, size * 0.42, size * 0.36)
    return svg(size, size, pre + body)

def banner(W, H, subtitle=None, tagline=None, social=False):
    parts = [sky(W, H), stars(W, H * 0.7, int(W / 22)), clouds(W)]
    gu = 10
    gy = H - (60 if not social else 60)
    parts.append(ground(W, H, gy, gu))
    if social:
        bw = 112
        b, _ = block(W / 2, 150, bw)
        parts.append(b)
        u = 14
        tw = text_width("MINEGRAM", u)
        ty = 318
        parts.append(pixel_text("MINEGRAM", (W - tw) / 2, ty, u, "#FFF6DE", shadow=C["outline"], depth=2, hi="#FFFFFF"))
        ny = ty + 7 * u + 32
        if subtitle:
            c, cw = chip(0, 0, subtitle, 5)
            parts.append(f'<g transform="translate({(W-cw)/2:.0f},{ny:.0f})">{c}</g>')
            ny += 55
        if tagline:
            parts.append(f'<text x="{W/2}" y="{ny + 42}" text-anchor="middle" font-family="{KFONT}" font-weight="700" font-size="28" fill="#D7EFCB">{tagline}</text>')
        return svg(W, H, "".join(parts))
    bw = 108
    b, _ = block(250, gy - bw * 1.12 - 4, bw)
    parts.append(b)
    u = 15
    tx = 450
    block_h = 7 * u + (66 + 26 if subtitle else 0) + (52 if tagline else 0)
    ty = (gy - block_h) / 2 - 4
    parts.append(pixel_text("MINEGRAM", tx, ty, u, "#FFF6DE", shadow=C["outline"], depth=2, hi="#FFFFFF"))
    ny = ty + 7 * u + 26
    if subtitle:
        c, cw = chip(0, 0, subtitle, 6)
        parts.append(f'<g transform="translate({tx},{ny:.1f})">{c}</g>')
        ny += 66 + 4
    if tagline:
        parts.append(f'<text x="{tx + 2}" y="{ny + 40:.1f}" font-family="{KFONT}" font-weight="700" font-size="28" fill="#D7EFCB">{tagline}</text>')
    return svg(W, H, "".join(parts))

def banner_animated(W=1280, H=400, tagline="", url=""):
    """Org banner with SMIL motion: twinkling stars, drifting clouds, floating block,
    waving wordmark, shooting stars and a blinking link chip. Renders statically where SMIL is off."""
    r = random.Random(3)
    ease = 'calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"'
    parts = [sky(W, H)]
    parts.append(
        '<defs><linearGradient id="trail" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#FFF6D8" stop-opacity="0"/><stop offset="1" stop-color="#FFF6D8" stop-opacity=".9"/>'
        '</linearGradient></defs>'
    )
    # twinkling stars
    for _ in range(int(W / 20)):
        x, y = r.uniform(0, W), r.uniform(0, H * 0.72)
        s = r.choice([3, 3, 4, 6])
        o = r.choice([0.35, 0.55, 0.85])
        dur, beg = r.uniform(2.2, 5.5), r.uniform(0, 4)
        parts.append(
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{s}" height="{s}" fill="#FFF6D8" opacity="{o}">'
            f'<animate attributeName="opacity" values="{o};{o*0.15:.2f};{o}" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></rect>'
        )
    # drifting clouds (two copies for a seamless loop)
    cl = clouds(W, seed=9, y_max=130)
    parts.append(
        f'<g>{cl}<g transform="translate({-W},0)">{cl}</g>'
        f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{W} 0" dur="90s" repeatCount="indefinite"/></g>'
    )
    # shooting stars
    for (x0, y0, beg) in [(520, 20, 1.5), (880, 50, 6.0)]:
        x1, y1 = x0 + 300, y0 + 120
        parts.append(
            f'<g opacity="0" transform="translate({x0},{y0})">'
            f'<line x1="-70" y1="-28" x2="0" y2="0" stroke="url(#trail)" stroke-width="3" stroke-linecap="round"/>'
            f'<rect x="-2.5" y="-2.5" width="5" height="5" fill="#FFFFFF"/>'
            f'<animateTransform attributeName="transform" type="translate" values="{x0} {y0};{x0} {y0};{x1} {y1};{x1} {y1}" keyTimes="0;0.6;0.7;1" dur="9s" begin="{beg}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.6;0.63;0.7;1" dur="9s" begin="{beg}s" repeatCount="indefinite"/>'
            f'</g>'
        )
    gy = H - 60
    parts.append(ground(W, H, gy, 10))
    # floating block with breathing shadow
    bw = 108
    body, _ = block(250, gy - bw * 1.12 - 4, bw)
    cut = body.index("/>") + 2
    shadow, cube = body[:cut], body[cut:]
    rx = bw * 1.05
    shadow = shadow.replace(
        "/>",
        f'><animate attributeName="rx" values="{rx:.1f};{rx*0.86:.1f};{rx:.1f}" dur="3.2s" repeatCount="indefinite" {ease}/>'
        f'<animate attributeName="opacity" values=".18;.10;.18" dur="3.2s" repeatCount="indefinite" {ease}/></ellipse>',
        1,
    )
    parts.append(shadow)
    parts.append(
        f'<g>{cube}<animateTransform attributeName="transform" type="translate" values="0 0;0 -9;0 0" dur="3.2s" repeatCount="indefinite" {ease}/></g>'
    )
    # waving wordmark, one group per letter
    u, tx = 15, 450
    ty = (gy - (7 * u + 52 + 50)) / 2 - 2
    cx = tx
    for i, ch in enumerate("MINEGRAM"):
        letter = pixel_text(ch, cx, ty, u, "#FFF6DE", shadow=C["outline"], depth=2, hi="#FFFFFF")
        parts.append(
            f'<g>{letter}<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 -10;0 0;0 0" keyTimes="0;0.05;0.11;1" dur="5s" begin="{0.6 + i*0.09:.2f}s" repeatCount="indefinite"/></g>'
        )
        cx += (len(FONT[ch][0]) + 1) * u
    ny = ty + 7 * u + 26
    if tagline:
        parts.append(f'<text x="{tx + 2}" y="{ny + 30:.1f}" font-family="{KFONT}" font-weight="700" font-size="28" fill="#D7EFCB">{tagline}</text>')
        ny += 50
    if url:
        cw = 26 + len(url) * 12.5
        parts.append(
            f'<g transform="translate({tx + 2},{ny:.1f})">'
            f'<rect width="{cw:.0f}" height="36" fill="{C["grass_r"]}"/>'
            f'<rect width="{cw:.0f}" height="4" fill="{C["grass_top"]}"/>'
            f'<rect y="32" width="{cw:.0f}" height="4" fill="{C["grass_r_lo"]}"/>'
            f'<path d="M12 11 L21 18 L12 25 Z" fill="#FFF6DE"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></path>'
            f'<text x="30" y="25" font-family="SFMono-Regular, Menlo, Consolas, monospace" font-weight="700" font-size="19" fill="#FFFFFF">{url}</text>'
            f'</g>'
        )
    return svg(W, H, "".join(parts))

files = {
    "banner-org-animated.svg": banner_animated(tagline="마인크래프트 유저를 위한 커뮤니티 플랫폼", url="minegram.store"),
    "minegram-logo.svg": logo(512),
    "minegram-avatar.svg": logo(512, bg="tile"),
    "banner-org.svg": banner(1280, 400, tagline="마인크래프트 유저를 위한 커뮤니티 플랫폼"),
    "banner-frontend.svg": banner(1280, 400, subtitle="FRONTEND", tagline="React · TypeScript · Vite"),
    "banner-backend.svg": banner(1280, 400, subtitle="API SERVER", tagline="Java 21 · Spring Boot · Hexagonal"),
    "social-frontend.svg": banner(1280, 640, subtitle="FRONTEND", tagline="마인크래프트 유저를 위한 커뮤니티", social=True),
    "social-backend.svg": banner(1280, 640, subtitle="API SERVER", tagline="마인크래프트 유저를 위한 커뮤니티", social=True),
}
for name, content in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(content)
print("\n".join(files))
