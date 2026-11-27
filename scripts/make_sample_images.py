"""Draw the placeholder images for the fictional sample projects and the template.

Writes cover.jpg (1200x675), architecture.png and, for some projects, app.png into
each sample project folder, plus cover.png and architecture.png into _template/.
The images are only for the samples: delete this script with the sample projects.

Usage (needs Pillow):  python3 scripts/make_sample_images.py
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
AVENIR = "/System/Library/Fonts/Avenir Next.ttc"  # macOS; other systems use DejaVu
FACES = {"bold": 0, "demi": 2, "medium": 5, "regular": 7}


def font(size, weight="regular"):
    try:
        return ImageFont.truetype(AVENIR, size, index=FACES[weight])
    except OSError:
        name = "DejaVuSans-Bold.ttf" if weight in ("bold", "demi") else "DejaVuSans.ttf"
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            return ImageFont.load_default(size)


def fit(d, text, size, weight, max_width):
    """Largest font, from `size` down, at which `text` is at most max_width pixels wide."""
    while size > 12 and d.textlength(text, font=font(size, weight)) > max_width:
        size -= 1
    return font(size, weight)


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


# slug: (title, term label, folder, gradient start, gradient end, motif, architecture, app)
PROJECTS = {
    "docket": ("Docket", "AC215 · Fall 2025", "ac215-fall-2025", "#1d3557", "#457b9d", "docs",
               [("Scraper", "Cloud Run job"), ("Parse + chunk", "PDF to text"),
                ("Embed", "text-embedding model"), ("Vector store", "ChromaDB on GKE")],
               [("Residents", "web browser"), ("Frontend", "Next.js"),
                ("RAG API", "FastAPI on GKE")], "chat"),
    "birdbeat": ("BirdBeat", "AC215 · Fall 2025", "ac215-fall-2025", "#2d6a4f", "#95d5b2", "wave",
                 [("Recordings", "volunteer uploads"), ("Spectrograms", "Dataflow job"),
                  ("Train", "Vertex AI"), ("Model registry", "Vertex AI")],
                 [("Birders", "phone browser"), ("Web app", "React PWA"),
                  ("Inference", "Cloud Run")], "predict"),
    "shelflife": ("ShelfLife", "AC215 · Fall 2025", "ac215-fall-2025", "#bc4b51", "#f4a259", "fruit",
                  [("Photos", "food-bank volunteers"), ("Label", "Label Studio"),
                   ("Train", "Vertex AI"), ("Model registry", "Vertex AI")],
                  [("Volunteers", "tablet"), ("Web app", "Svelte"),
                   ("Inference", "FastAPI on GKE")], None),
    "tidewatch": ("Tidewatch", "CSCI E-115 · Fall 2025", "csci-e115-fall-2025", "#023e8a", "#48cae4",
                  "tide",
                  [("Tide gauges", "NOAA API"), ("Weather", "forecast API"),
                   ("Features", "Cloud Run job"), ("Train", "LightGBM")],
                  [("Residents", "SMS + web"), ("Dashboard", "Streamlit"),
                   ("Forecast API", "Cloud Run")], None),
    "leaselens": ("LeaseLens", "CSCI E-115 · Fall 2025", "csci-e115-fall-2025", "#5a189a", "#c77dff",
                  "lens",
                  [("Leases", "public samples"), ("OCR", "Document AI"),
                   ("Fine-tune", "LoRA on 8B model"), ("Model registry", "Vertex AI")],
                  [("Renters", "web browser"), ("Frontend", "React"),
                   ("LLM service", "vLLM on GKE")], None),
    "greenroute": ("GreenRoute", "AC215 · Fall 2024", "ac215-fall-2024", "#386641", "#a7c957", "route",
                   [("Sensors", "air-quality API"), ("Street graph", "OpenStreetMap"),
                    ("Forecast", "XGBoost"), ("Exposure map", "GCS + Redis")],
                   [("Cyclists", "phone browser"), ("Map app", "React + Leaflet"),
                    ("Routing API", "FastAPI on GKE")], "map"),
    "sketch2site": ("Sketch2Site", "AC215 · Fall 2024", "ac215-fall-2024", "#3a0ca3", "#4cc9f0",
                    "sketch",
                    [("Sketches", "synthetic + real"), ("Pairs", "sketch to HTML"),
                     ("Fine-tune", "vision-language model"), ("Model registry", "Hugging Face")],
                    [("Designers", "web browser"), ("Editor", "Next.js"),
                     ("Generate API", "Cloud Run GPU")], None),
    "replaycoach": ("ReplayCoach", "CSCI E-115 · Fall 2025", "csci-e115-fall-2025", "#e85d04", "#ffba08",
                    "pose",
                    [("Videos", "phone uploads"), ("Pose", "keypoint model"),
                     ("Shot features", "Python job"), ("Player history", "Firestore")],
                    [("Players", "phone browser"), ("Web app", "React"),
                     ("Analysis API", "FastAPI on GKE")], None),
}


def gradient(w, h, c1, c2):
    img = Image.new("RGB", (w, h))
    px = img.load()
    a, b = hex_rgb(c1), hex_rgb(c2)
    for y in range(h):
        for x in range(w):
            px[x, y] = mix(a, b, min(1.0, (0.75 * x / w + 0.5 * y / h)))
    return img


# ---------------------------------------------------------------- cover motifs
# Each motif draws in white on a transparent layer, inside box (x0, y0, x1, y1).

def motif_docs(d, box, rnd):
    x0, y0, x1, y1 = box
    for i, (dx, dy) in enumerate([(60, 70), (25, 35), (-10, 0)]):
        left, top = x0 + 90 + dx, y0 + 40 + dy
        d.rounded_rectangle([left, top, left + 260, top + 330], 18,
                            fill=(255, 255, 255, 70 + 50 * i), outline=(255, 255, 255, 200), width=3)
    left, top = x0 + 80, y0 + 40
    for j in range(9):
        width = rnd.choice([200, 180, 150, 210, 120])
        d.rounded_rectangle([left + 25, top + 40 + j * 30, left + 25 + width, top + 52 + j * 30],
                            6, fill=(255, 255, 255, 200))
    bx, by = x0 + 300, y0 + 300
    d.rounded_rectangle([bx, by, bx + 230, by + 120], 40, fill=(255, 255, 255, 235))
    d.polygon([(bx + 40, by + 115), (bx + 20, by + 160), (bx + 90, by + 118)], fill=(255, 255, 255, 235))
    for k in range(3):
        cx = bx + 70 + k * 45
        d.ellipse([cx - 11, by + 49, cx + 11, by + 71], fill=(29, 53, 87, 230))


def motif_wave(d, box, rnd):
    x0, y0, x1, y1 = box
    mid, n = (y0 + y1) // 2, 34
    step = (x1 - x0 - 40) / n
    for i in range(n):
        env = math.sin(math.pi * i / (n - 1)) ** 1.5
        h = 30 + env * 200 * (0.55 + 0.45 * rnd.random())
        x = x0 + 20 + i * step
        d.rounded_rectangle([x, mid - h, x + step * 0.55, mid + h], 6, fill=(255, 255, 255, 215))


def motif_fruit(d, box, rnd):
    x0, y0, x1, y1 = box
    for cx, cy, r in [(150, 170, 95), (310, 140, 75), (270, 290, 85), (440, 250, 70), (430, 110, 50)]:
        d.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r],
                  fill=(255, 255, 255, 90 + rnd.randint(0, 80)), outline=(255, 255, 255, 230), width=4)
        d.line([x0 + cx, y0 + cy - r, x0 + cx + 10, y0 + cy - r - 28], fill=(255, 255, 255, 230), width=6)
    bx, by = x0 + 70, y0 + 420
    for i in range(10):
        a = 120 + i * 13
        d.rounded_rectangle([bx + i * 42, by, bx + i * 42 + 36, by + 28], 6, fill=(255, 255, 255, a))


def motif_tide(d, box, rnd):
    x0, y0, x1, y1 = box
    for k, (amp, phase, base, alpha) in enumerate(
            [(45, 0.0, 200, 120), (55, 1.2, 270, 170), (60, 2.1, 340, 230)]):
        pts = [(x, y0 + base + amp * math.sin(phase + (x - x0) / 70)) for x in range(x0, x1 + 1, 6)]
        d.line(pts, fill=(255, 255, 255, alpha), width=10, joint="curve")
    for i in range(7):
        x = x0 + 50 + i * 70
        y = y0 + 120 + 30 * math.sin(i / 1.3)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 255, 255, 230))


def motif_lens(d, box, rnd):
    x0, y0, x1, y1 = box
    left, top = x0 + 60, y0 + 30
    d.rounded_rectangle([left, top, left + 330, top + 420], 18, fill=(255, 255, 255, 80),
                        outline=(255, 255, 255, 220), width=3)
    for j in range(11):
        width = rnd.choice([270, 250, 220, 280, 160])
        fill = (255, 214, 10, 230) if j in (3, 4, 8) else (255, 255, 255, 190)
        d.rounded_rectangle([left + 30, top + 40 + j * 33, left + 30 + width, top + 54 + j * 33], 6, fill=fill)
    cx, cy, r = left + 330, top + 300, 85
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, 245), width=16)
    d.line([cx + 60, cy + 60, cx + 140, cy + 140], fill=(255, 255, 255, 245), width=26)


def motif_route(d, box, rnd):
    x0, y0, x1, y1 = box
    for i in range(8):
        x = x0 + 30 + i * 68
        d.line([x, y0 + 20, x + rnd.randint(-20, 20), y1 - 20], fill=(255, 255, 255, 70), width=5)
    for j in range(6):
        y = y0 + 40 + j * 80
        d.line([x0 + 10, y, x1 - 10, y + rnd.randint(-15, 15)], fill=(255, 255, 255, 70), width=5)
    route = [(x0 + 60, y1 - 60), (x0 + 60, y0 + 360), (x0 + 200, y0 + 360), (x0 + 200, y0 + 200),
             (x0 + 400, y0 + 200), (x0 + 400, y0 + 80), (x1 - 60, y0 + 80)]
    d.line(route, fill=(255, 255, 255, 245), width=14, joint="curve")
    for (x, y), r in [(route[0], 20), (route[-1], 26)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255), outline=(56, 102, 65, 255), width=6)


def dashed_rect(d, rect, fill, width=4, dash=16):
    x0, y0, x1, y1 = rect
    for x in range(int(x0), int(x1), dash * 2):
        d.line([x, y0, min(x + dash, x1), y0], fill=fill, width=width)
        d.line([x, y1, min(x + dash, x1), y1], fill=fill, width=width)
    for y in range(int(y0), int(y1), dash * 2):
        d.line([x0, y, x0, min(y + dash, y1)], fill=fill, width=width)
        d.line([x1, y, x1, min(y + dash, y1)], fill=fill, width=width)


def motif_sketch(d, box, rnd):
    x0, y0, x1, y1 = box
    w = (x1 - x0 - 120) // 2
    white = (255, 255, 255, 230)
    for rect in [(0, 40, w, 100), (0, 130, w * 0.45, 330), (w * 0.55, 130, w, 220), (w * 0.55, 240, w, 330)]:
        dashed_rect(d, (x0 + rect[0], y0 + rect[1], x0 + rect[2], y0 + rect[3]), white)
    ax = x0 + w + 20
    d.line([ax, y0 + 200, ax + 70, y0 + 200], fill=white, width=10)
    d.polygon([(ax + 70, y0 + 180), (ax + 100, y0 + 200), (ax + 70, y0 + 220)], fill=white)
    rx = x0 + w + 120
    for rect, a in [((0, 40, w, 100), 240), ((0, 130, w * 0.45, 330), 150),
                    ((w * 0.55, 130, w, 220), 200), ((w * 0.55, 240, w, 330), 200)]:
        d.rounded_rectangle([rx + rect[0], y0 + rect[1], rx + rect[2], y0 + rect[3]], 10,
                            fill=(255, 255, 255, a))


def motif_pose(d, box, rnd):
    x0, y0, x1, y1 = box
    pts = {"head": (130, 120), "neck": (130, 175), "hip": (135, 320), "elbow": (190, 140),
           "hand": (215, 70), "elbow2": (80, 230), "hand2": (95, 300), "knee": (110, 400),
           "foot": (120, 470), "knee2": (170, 400), "foot2": (175, 470)}
    p = {k: (x0 + v[0], y0 + v[1]) for k, v in pts.items()}
    white = (255, 255, 255, 235)
    for a, b in [("neck", "hip"), ("neck", "elbow"), ("elbow", "hand"), ("neck", "elbow2"),
                 ("elbow2", "hand2"), ("hip", "knee"), ("knee", "foot"), ("hip", "knee2"), ("knee2", "foot2")]:
        d.line([p[a], p[b]], fill=white, width=10)
    hx, hy = p["head"]
    d.ellipse([hx - 30, hy - 30, hx + 30, hy + 30], outline=white, width=8)
    for k in p:
        if k != "head":
            x, y = p[k]
            d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(232, 93, 4, 255), outline=white, width=4)
    sx, sy = p["hand"]
    tx, ty = x0 + 520, y0 + 170
    for i in range(1, 15):
        t = i / 15
        x = sx + (tx - sx) * t
        y = sy + (ty - sy) * t - 260 * t * (1 - t)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255, 200))
    d.ellipse([tx - 45, ty - 12, tx + 45, ty + 12], outline=white, width=7)
    d.line([tx + 45, ty, tx + 45, ty - 120], fill=white, width=7)


MOTIFS = {"docs": motif_docs, "wave": motif_wave, "fruit": motif_fruit, "tide": motif_tide,
          "lens": motif_lens, "route": motif_route, "sketch": motif_sketch, "pose": motif_pose}


def draw_cover(slug, title, term, c1, c2, motif):
    w, h = 1200, 675
    img = gradient(w, h, c1, c2).convert("RGBA")
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rnd = random.Random(slug)
    for _ in range(5):  # soft background circles
        r = rnd.randint(120, 260)
        cx, cy = rnd.randint(0, w), rnd.randint(0, h)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 18))
    MOTIFS[motif](d, (600, 100, 1150, 600), rnd)
    img = Image.alpha_composite(img, layer)
    d = ImageDraw.Draw(img)
    pill = font(26, "demi")
    label = "SAMPLE PROJECT"
    tw = d.textlength(label, font=pill)
    d.rounded_rectangle([70, 205, 70 + tw + 44, 255], 25, fill=(255, 255, 255, 235))
    d.text((92, 230), label, font=pill, fill=hex_rgb(c1), anchor="lm")
    big = font(104 if len(title) < 10 else 88, "bold")
    d.text((66, 340), title, font=big, fill="white", anchor="lm")
    d.text((72, 430), term, font=font(36, "medium"), fill=(255, 255, 255, 230), anchor="lm")
    return img.convert("RGB")


# ---------------------------------------------------------------- architecture

def arrow(d, a, b, color, width=6, head=18):
    d.line([a, b], fill=color, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    p1 = (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45))
    p2 = (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))
    d.polygon([b, p1, p2], fill=color)


def draw_architecture(title, c1, top, bottom):
    w, h = 1600, 860
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    accent = hex_rgb(c1)
    tint = mix(accent, (255, 255, 255), 0.88)
    lane_bg = (246, 247, 249)
    bw, bh, gap = 300, 150, 76
    lanes = [("Offline · data and training", top, 40), ("Online · serving", bottom, 460)]
    right_edge = w - 60
    centers = []
    for label, boxes, y in lanes:
        d.rounded_rectangle([30, y, w - 30, y + 360], 28, fill=lane_bg)
        d.text((62, y + 44), label.upper(), font=font(26, "demi"), fill=(90, 96, 105), anchor="lm")
        n = len(boxes)
        x_start = right_edge - n * bw - (n - 1) * gap
        row = []
        for i, (name, tech) in enumerate(boxes):
            x = x_start + i * (bw + gap)
            top_y = y + 120
            d.rounded_rectangle([x, top_y, x + bw, top_y + bh], 22, fill=tint, outline=accent, width=4)
            d.text((x + bw / 2, top_y + 58), name, font=fit(d, name, 36, "bold", bw - 30),
                   fill=(30, 33, 38), anchor="mm")
            d.text((x + bw / 2, top_y + 104), tech, font=fit(d, tech, 27, "regular", bw - 30),
                   fill=(85, 90, 98), anchor="mm")
            row.append((x, top_y))
            if i:
                arrow(d, (x - gap + 8, top_y + bh / 2), (x - 8, top_y + bh / 2), accent)
        centers.append(row)
    (tx, ty), (bx, by) = centers[0][-1], centers[1][-1]
    arrow(d, (tx + bw / 2, ty + bh + 8), (bx + bw / 2, by - 8), accent, width=7, head=22)
    return img


# ---------------------------------------------------------------- app mock-ups

def draw_app(title, c1, kind):
    w, h = 1400, 860
    accent = hex_rgb(c1)
    img = Image.new("RGB", (w, h), (233, 236, 240))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([20, 20, w - 20, h - 20], 22, fill="white", outline=(205, 210, 216), width=2)
    d.rounded_rectangle([20, 20, w - 20, 84], 22, fill=(244, 245, 247))
    d.rectangle([20, 60, w - 20, 84], fill=(244, 245, 247))
    for i, col in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        d.ellipse([48 + i * 30, 42, 64 + i * 30, 58], fill=col)
    d.rounded_rectangle([420, 36, 980, 66], 15, fill="white")
    d.text((700, 51), f"{title.lower()}.example.app", font=font(20), fill=(110, 115, 122), anchor="mm")
    d.rectangle([22, 84, w - 22, 150], fill=accent)
    d.text((60, 117), title, font=font(34, "bold"), fill="white", anchor="lm")
    d.text((w - 60, 117), "SAMPLE", font=font(22, "demi"), fill=(255, 255, 255), anchor="rm")
    grey, dark = (226, 229, 233), (40, 44, 50)
    if kind == "chat":
        d.rounded_rectangle([640, 190, 1330, 260], 22, fill=mix(accent, (255, 255, 255), 0.85))
        d.text((670, 225), "When did the council vote on the bike lanes?", font=font(26, "medium"),
               fill=dark, anchor="lm")
        d.rounded_rectangle([70, 300, 1100, 620], 22, fill=(247, 248, 250), outline=grey, width=2)
        for j, width in enumerate([900, 940, 860, 700, 520]):
            d.rounded_rectangle([110, 340 + j * 40, 110 + width, 358 + j * 40], 8, fill=grey)
        for k, cite in enumerate(["Mar 12 · item 7", "Apr 2 · item 3", "Apr 16 · item 11"]):
            x = 110 + k * 250
            d.rounded_rectangle([x, 560, x + 225, 600], 20, fill=mix(accent, (255, 255, 255), 0.8))
            d.text((x + 112, 580), cite, font=font(21, "demi"), fill=accent, anchor="mm")
        d.rounded_rectangle([70, 720, 1180, 790], 35, fill="white", outline=grey, width=3)
        d.text((110, 755), "Ask about a meeting, a vote, or a budget item", font=font(24),
               fill=(150, 154, 160), anchor="lm")
        d.ellipse([1200, 720, 1270, 790], fill=accent)
        arrow(d, (1218, 755), (1254, 755), (255, 255, 255), width=6, head=14)
    elif kind == "predict":
        d.rounded_rectangle([70, 200, 650, 780], 24, fill=(247, 248, 250), outline=grey, width=2)
        rnd = random.Random(title)
        for i in range(48):
            x = 100 + i * 11
            amp = 40 + 160 * abs(math.sin(i / 5)) * (0.5 + 0.5 * rnd.random())
            d.rounded_rectangle([x, 490 - amp, x + 7, 490 + amp], 3, fill=accent)
        d.text((360, 730), "backyard_clip_10s.wav", font=font(24, "medium"), fill=(90, 95, 102), anchor="mm")
        d.text((730, 220), "Top predictions", font=font(34, "bold"), fill=dark, anchor="lm")
        for k, (name, p) in enumerate([("Northern cardinal", 0.86), ("Tufted titmouse", 0.08),
                                       ("Carolina wren", 0.03)]):
            y = 300 + k * 140
            d.text((730, y), name, font=font(28, "demi"), fill=dark, anchor="lm")
            d.text((1320, y), f"{p:.0%}", font=font(28, "demi"), fill=dark, anchor="rm")
            d.rounded_rectangle([730, y + 34, 1320, y + 62], 14, fill=grey)
            d.rounded_rectangle([730, y + 34, 730 + int(590 * max(p, 0.04)), y + 62], 14, fill=accent)
    elif kind == "map":
        d.rectangle([22, 150, 920, h - 22], fill=(236, 241, 232))
        rnd = random.Random(title)
        for i in range(12):
            x = 40 + i * 78
            d.line([x, 150, x + rnd.randint(-30, 30), h - 22], fill="white", width=10)
        for j in range(8):
            y = 190 + j * 86
            d.line([22, y, 920, y + rnd.randint(-20, 20)], fill="white", width=10)
        fast = [(120, 760), (120, 300), (780, 300), (780, 230)]
        clean = [(120, 760), (360, 760), (360, 470), (620, 470), (620, 230), (780, 230)]
        d.line(fast, fill=(170, 175, 182), width=12, joint="curve")
        d.line(clean, fill=accent, width=14, joint="curve")
        for (x, y) in (clean[0], clean[-1]):
            d.ellipse([x - 18, y - 18, x + 18, y + 18], fill="white", outline=accent, width=7)
        d.text((960, 210), "Cleaner route", font=font(34, "bold"), fill=dark, anchor="lm")
        for k, (lab, val) in enumerate([("PM2.5 exposure", "-31%"), ("Extra time", "+3 min"),
                                        ("Distance", "4.8 km")]):
            y = 300 + k * 120
            d.rounded_rectangle([960, y, 1340, y + 96], 18, fill=(247, 248, 250), outline=grey, width=2)
            d.text((990, y + 48), lab, font=font(25, "medium"), fill=(90, 95, 102), anchor="lm")
            d.text((1315, y + 48), val, font=font(30, "bold"), fill=accent, anchor="rm")
    return img


def placeholder(path, size, heading, detail):
    w, h = size
    img = gradient(w, h, "#d9dde3", "#f3f4f6")
    d = ImageDraw.Draw(img)
    dashed_rect(d, (40, 40, w - 40, h - 40), (140, 146, 156), width=5, dash=20)
    d.text((w / 2, h / 2 - 30), heading, font=font(64, "bold"), fill=(80, 86, 96), anchor="mm")
    d.text((w / 2, h / 2 + 50), detail, font=font(32), fill=(100, 106, 116), anchor="mm")
    img.save(path, optimize=True)


def main():
    for slug, (title, term, folder, c1, c2, motif, top, bottom, app) in PROJECTS.items():
        out = ROOT / "projects" / folder / slug
        out.mkdir(parents=True, exist_ok=True)
        draw_cover(slug, title, term, c1, c2, motif).save(out / "cover.jpg", quality=86, optimize=True)
        draw_architecture(title, c1, top, bottom).save(out / "architecture.png", optimize=True)
        if app:
            draw_app(title, c1, app).save(out / "app.png", optimize=True)
        print("wrote", out.relative_to(ROOT))
    placeholder(ROOT / "_template" / "cover.png", (1200, 675), "Your cover image",
                "1200 × 675 px · PNG or JPG · under 1 MB")
    placeholder(ROOT / "_template" / "architecture.png", (1600, 860), "Your architecture diagram",
                "Replace this file. Keep it under 1 MB.")
    print("wrote _template/cover.png, _template/architecture.png")


if __name__ == "__main__":
    main()
