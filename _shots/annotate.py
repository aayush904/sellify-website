"""Crop real Cartezy app screenshots and draw numbered callouts.

Run: /Users/aayush/lemo-opuscar/.venv/bin/python _shots/annotate.py
Source: _shots/raw/*.jpg (1456x821 frames from the embedded app on the dev store).
Output: assets/img/docs/<name>.webp and a 720px copy for phones.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

HERE = Path(__file__).resolve().parent
RAW = HERE / 'raw'
OUT = HERE.parent / 'assets' / 'img' / 'docs'
OUT.mkdir(parents=True, exist_ok=True)
PHONE_W = 720
S = 2
MARK = (18, 184, 134)      # Cartezy mint
WHITE = (255, 255, 255)
FONT = '/System/Library/Fonts/HelveticaNeue.ttc'
G = 64  # gutter for the badges so nothing in the app is covered


def font(size):
    return ImageFont.truetype(FONT, size * S, index=1)


ED = (190, 44, 1432, 764)  # editor frame without the admin sidebar and the Sidekick bar
# name: (raw file, crop, [(n, box, side, label)])
SHOTS = {
    'home': ('00-dashboard.jpg', (190, 44, 1432, 690), [
        (1, (210, 126, 1418, 212), 'l', 'Last 30 days'),
        (2, (1334, 14, 1410, 36), 'r', 'Create offer'),
        (3, (210, 494, 1406, 666), 'l', 'Live offers'),
    ]),
    'gallery': ('01-gallery.jpg', (190, 60, 1440, 740), [
        (1, (210, 108, 480, 130), 'l', 'Filter by placement'),
        (2, (198, 158, 434, 438), 'l', 'Each card is the real widget'),
    ]),
    'qb-tiers': ('11-qb-tiers.jpg', ED, [
        (1, (224, 196, 896, 248), 'l', 'Quantity, label, badge'),
        (2, (566, 538, 896, 566), 'l', 'Percent off per tier'),
        (3, (976, 286, 1378, 470), 'r', 'Live preview'),
    ]),
    'qb-design': ('13-qb-design.jpg', ED, [
        (1, (210, 70, 792, 178), 'l', 'Templates'),
        (2, (222, 234, 404, 284), 'l', 'Layout'),
        (3, (210, 476, 910, 652), 'l', 'Colours, shape, text'),
    ]),
    'bundle': ('20-bundle-basics.jpg', ED, [
        (1, (210, 160, 910, 356), 'l', 'Name and headline'),
        (2, (210, 440, 310, 462), 'l', 'Choose products'),
        (3, (210, 600, 910, 638), 'l', 'Bundle discount'),
        (4, (976, 290, 1378, 530), 'r', 'Live preview'),
    ]),
    'stacking': ('21-bundle-discount.jpg', ED, [
        (1, (210, 344, 910, 420), 'l', 'Where it shows'),
        (2, (210, 528, 910, 628), 'l', 'Discount stacking'),
    ]),
    'fbt': ('30-fbt.jpg', ED, [
        (1, (210, 440, 310, 462), 'l', 'Pick the matching items'),
        (2, (210, 600, 910, 638), 'l', 'Discount when all are added'),
        (3, (976, 370, 1378, 512), 'r', 'Shoppers untick what they skip'),
    ]),
    'mixmatch': ('40-mixmatch.jpg', ED, [
        (1, (210, 440, 910, 512), 'l', 'Collection to mix from'),
        (2, (222, 632, 896, 680), 'l', 'How many, label'),
        (3, (976, 290, 1378, 326), 'r', 'Progress to the deal'),
    ]),
    'bxgy': ('50-bxgy.jpg', ED, [
        (1, (210, 440, 910, 486), 'l', 'Which products'),
        (2, (210, 570, 910, 616), 'l', 'Buy, get, at % off'),
        (3, (210, 632, 410, 690), 'l', 'Repeat, different items'),
    ]),
    'freegift': ('60-freegift.jpg', ED, [
        (1, (210, 440, 360, 462), 'l', 'Choose the gift'),
        (2, (210, 476, 910, 524), 'l', 'Cart amount that unlocks it'),
        (3, (976, 290, 1378, 390), 'r', 'Progress bar in the cart'),
    ]),
    'cartgoals': ('70-cartgoals.jpg', ED, [
        (1, (224, 452, 896, 500), 'l', 'First goal'),
        (2, (224, 566, 896, 668), 'l', 'Second goal'),
        (3, (210, 720, 270, 742), 'l', 'Add goal'),
        (4, (976, 290, 1378, 390), 'r', 'Live bar'),
    ]),
    'cartupsell': ('80-cartupsell.jpg', ED, [
        (1, (210, 440, 310, 462), 'l', 'Products to suggest'),
        (2, (210, 538, 830, 570), 'l', 'Popup after add to cart'),
        (3, (210, 584, 910, 630), 'l', 'Optional discount'),
    ]),
    'checkout': ('90-checkout.jpg', ED, [
        (1, (210, 440, 310, 462), 'l', 'Products to suggest'),
        (2, (210, 536, 910, 582), 'l', 'Discount'),
        (3, (210, 622, 872, 642), 'l', 'Add the checkout block'),
    ]),
    'drawer': ('A0-drawer.jpg', (410, 56, 1210, 764), [
        (1, (430, 196, 862, 450), 'l', 'Announcement bar'),
        (2, (430, 460, 862, 540), 'l', 'Trust badges, delivery'),
        (3, (430, 620, 862, 764), 'l', 'Add-ons, never pre-ticked'),
        (4, (892, 160, 1200, 636), 'r', 'Live drawer preview'),
    ]),
    'analytics': ('B0-analytics.jpg', ED, [
        (1, (210, 76, 396, 104), 'l', 'Date range'),
        (2, (210, 140, 1406, 230), 'l', 'Revenue, orders, views, adds'),
        (3, (198, 570, 1418, 760), 'l', 'By offer'),
    ]),
    'offers-list': ('02-offers-list.jpg', (190, 44, 1440, 350), [
        (1, (210, 80, 446, 104), 'l', 'Filter'),
        (2, (1352, 146, 1424, 334), 'r', 'Pause or duplicate'),
    ]),
    'ab-off': ('C0-ab-off.jpg', (190, 400, 1432, 570), [
        (1, (210, 520, 304, 542), 'l', 'Set up version B'),
    ]),
    'ab-setup': ('C1-ab-setup.jpg', (190, 420, 1432, 764), [
        (1, (210, 528, 910, 576), 'l', 'Share of visitors'),
        (2, (210, 588, 910, 636), 'l', 'Version B headline'),
        (3, (210, 648, 910, 764), 'l', 'Version B pricing'),
    ]),
    'store-qb': ('S0-store-qb.jpg', (140, 60, 1400, 740), [
        (1, (952, 400, 1374, 726), 'l', 'The widget on your product page'),
    ]),
    'store-cart': ('S1-store-cart.jpg', (30, 220, 1400, 680), [
        (1, (50, 230, 1374, 318), 'l', 'Cart goals bar'),
        (2, (222, 484, 350, 500), 'l', 'Discount on the line'),
        (3, (50, 556, 1374, 670), 'l', 'Cart upsell'),
    ]),
    'embed': ('T0-embed.jpg', (0, 44, 245, 200), [
        (1, (10, 140, 234, 180), 'r', 'Switch on Cartezy, then Save'),
    ]),
}


def badge(d, c, n):
    r = 16 * S
    d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=MARK, outline=WHITE, width=3 * S)
    d.text((c[0], c[1] + 1 * S), str(n), font=font(17), fill=WHITE, anchor='mm')


def arrow(d, a, b):
    d.line((a, b), fill=MARK, width=4 * S)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    L = 13 * S
    p1 = (b[0] - L * math.cos(ang - 0.5), b[1] - L * math.sin(ang - 0.5))
    p2 = (b[0] - L * math.cos(ang + 0.5), b[1] - L * math.sin(ang + 0.5))
    d.polygon((b, p1, p2), fill=MARK)


def render(name, src, crop, marks):
    shot = Image.open(RAW / src).convert('RGB').crop(crop)
    bg = (246, 246, 247)
    sides = {m[2] for m in marks}
    gl = G if 'l' in sides else 0
    gr = G if 'r' in sides else 0
    canvas = Image.new('RGB', (shot.width + gl + gr, shot.height), bg)
    canvas.paste(shot, (gl, 0))
    im = canvas.resize((canvas.width * S, canvas.height * S), Image.LANCZOS)
    W, H = im.size
    T = lambda x, y: ((x - crop[0] + gl) * S, (y - crop[1]) * S)
    d = ImageDraw.Draw(im)
    used = {'l': [], 'r': []}
    for n, (x0, y0, x1, y1), side, _label in marks:
        a, b = T(x0, y0), T(x1, y1)
        pad = 5 * S
        rect = (a[0] - pad, a[1] - pad, b[0] + pad, b[1] + pad)
        d.rounded_rectangle(rect, radius=10 * S, outline=MARK, width=3 * S)
        mid = (rect[1] + rect[3]) / 2
        cy = mid
        for py in used[side]:
            if abs(py - cy) < 40 * S:
                cy = py + 40 * S
        cy = min(max(cy, 20 * S), H - 20 * S)
        used[side].append(cy)
        ty = cy if rect[1] < cy < rect[3] else mid
        if side == 'l':
            c = (gl * S / 2, cy); tip = (rect[0] - 3 * S, ty); start = (c[0] + 18 * S, cy)
        else:
            c = (W - gr * S / 2, cy); tip = (rect[2] + 3 * S, ty); start = (c[0] - 18 * S, cy)
        if abs(tip[0] - start[0]) > 8 * S:
            arrow(d, start, tip)
        badge(d, c, n)
    out = im.resize((int(im.width * 0.75), int(im.height * 0.75)), Image.LANCZOS)
    p = OUT / f'{name}.webp'
    out.save(p, 'WEBP', quality=86, method=6)
    if out.width > PHONE_W:
        out.resize((PHONE_W, round(out.height * PHONE_W / out.width)), Image.LANCZOS).save(
            OUT / f'{name}-{PHONE_W}.webp', 'WEBP', quality=84, method=6)
    return p, out.size


if __name__ == '__main__':
    import sys
    for name, (src, crop, marks) in SHOTS.items():
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue
        p, size = render(name, src, crop, marks)
        print(f'{name}\t{size[0]}x{size[1]}\t{p.stat().st_size // 1024} KB')


def write_sizes():
    import json
    sizes = {p.stem: Image.open(p).size for p in OUT.glob('*.webp') if not p.stem.endswith(f'-{PHONE_W}')}
    (OUT / 'sizes.json').write_text(json.dumps(sizes, indent=0))


if __name__ == '__main__':
    write_sizes()
