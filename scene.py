"""Scena 'wschod slonca w gorach' (FlatVector) -> osobne warstwy RGBA w layers/ + podglad preview.png
Plotno 1320x1920 (120 px zapasu z kazdej strony pod paralakse); kadr 1080x1920 = x od 120 do 1200.
Warstwa = roznica miedzy kolejnymi etapami rysunku (kazda warstwa dostaje swoj pelny obrys).
"""
import os, sys, time
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'skill', 'lib'))
from flatvector import FlatVector, tone, mix, hexc, PLUM, PINE, CREAM, EMBER, SAND

W, H, M = 1320, 1920, 120
X = lambda v: v + M                       # wspolrzedna kadru -> plotno
OUT = os.path.join(HERE, 'layers')
os.makedirs(OUT, exist_ok=True)
t0 = time.time()

SKY = ['#e98f80', '#f1a68b', '#f7be9b', '#fbd5b0']
HAZE = SKY[3]
fv = FlatVector(W, H, seed=21)
rng = np.random.default_rng(5)

snaps = []                                 # (nazwa, obraz float)


def snap(name):
    snaps.append((name, fv.img.copy()))
    print(f'  {name:10s} {time.time() - t0:5.1f}s', flush=True)


# ------------------------------------------------------------ 1 niebo (plaskie pasy)
fv.backdrop(SKY[0])
for y0, c in ((560, SKY[1]), (820, SKY[2]), (1010, SKY[3])):
    fv.fill(fv.rect(-100, y0, W + 100, H + 100), c, texture=0.5)
snap('sky')

# ------------------------------------------------------------ 2 slonce (wschodzi -> w animacji podjezdza w gore)
SUN = (X(300), 690, 118)
cx, cy, r = SUN
for k, c, a in ((2.7, '#f6b79a', 0.35), (2.05, '#f9cdb0', 0.45), (1.58, '#fbe0c6', 0.55)):
    fv.fill(fv.circle(cx, cy, r * k), c, a, texture=0)
n_rays = 18
for i in range(n_rays):
    a = np.radians(90 + 360 * i / n_rays)
    L = r * (1.16 + (0.62 if i % 2 == 0 else 0.36))
    w = np.radians(360 / n_rays * (0.22 if i % 2 == 0 else 0.18))
    base = r * 1.12
    pts = [(cx + base * np.cos(a - w), cy - base * np.sin(a - w)),
           (cx + L * np.cos(a), cy - L * np.sin(a)),
           (cx + base * np.cos(a + w), cy - base * np.sin(a + w))]
    fv.fill(fv.poly(pts, round=[2, 4, 2]), '#f5a85c' if i % 2 == 0 else '#f8c07a', lift=3, shadow=0.18)
disc = fv.circle(cx, cy, r)
fv.fill(disc, '#fff0d2', lift=6, shadow=0.22)
fv.fill(disc - disc.moved(-r * 0.16, -r * 0.12), '#f6dcb4', texture=0)
snap('sun')

# ------------------------------------------------------------ 3 chmury
for (x, y, w_, s_) in ((X(790), 440, 340, 1), (X(200), 470, 230, 2), (X(940), 880, 250, 3), (X(90), 330, 190, 4)):
    fv.cloud(x, y, w_, colour='#fde7d2', belly='#f0b3a3', lift=5, seed=s_)
snap('clouds')

# ------------------------------------------------------------ 4 gory (trzy plany, mgla powietrzna)
BASE = 1330
far = mix(PLUM, HAZE, 0.64)
mid = mix(PLUM, HAZE, 0.34)
main = tone(PLUM, -0.06)
fv.mountain((X(150), 975), (X(-250), BASE), (X(520), BASE), far, snow=0.0, lift=4, shade=-0.1, seed=1)
fv.mountain((X(990), 925), (X(600), BASE), (X(1400), BASE), far, snow=0.18, lift=4, shade=-0.1, seed=2)
fv.mountain((X(1290), 990), (X(1000), BASE), (X(1700), BASE), far, snow=0.0, lift=4, shade=-0.1, seed=3)
snap('mtn_far')
fv.mountain((X(920), 770), (X(500), BASE), (X(1340), BASE), mid, snow=0.22, lift=6, shade=-0.14, seed=4)
fv.mountain((X(20), 880), (X(-400), BASE), (X(430), BASE), mid, snow=0.2, lift=6, shade=-0.14, seed=5)
snap('mtn_mid')
fv.mountain((X(560), 585), (X(150), BASE), (X(1000), BASE), main, snow=0.25, lift=9, shade=-0.2, seed=6,
            ridge=[(X(585), 700), (X(548), 830), (X(595), 960), (X(575), BASE + 40)])
snap('mtn_main')

# ------------------------------------------------------------ 5 wzgorza i las (3 pasy w glab)
hill_far_c = mix(mix(PINE, PLUM, 0.5), HAZE, 0.22)
fv.land([(-60, 1215), (300, 1190), (700, 1228), (1020, 1198), (1400, 1222)], hill_far_c, lift=7, shadow=0.3)
pf = tone(hill_far_c, -0.11)
xs = np.sort(rng.uniform(-30, W + 30, 17))
for x in xs:
    h = rng.uniform(78, 125)
    fv.pine(x, 1250 + rng.uniform(-8, 12) - 0 * h, h, pf, tiers=2, lift=2)
fv.fill(fv.profile([(-60, 1262), (360, 1244), (780, 1268), (1100, 1246), (1400, 1262)]), mix(hill_far_c, PINE, 0.3), lift=6, shadow=0.3)
snap('hill_far')

hill_mid_c = mix(PINE, HAZE, 0.14)
fv.land([(-60, 1290), (260, 1268), (640, 1304), (980, 1274), (1400, 1296)], hill_mid_c, lift=8, shadow=0.34)
pm = tone(hill_mid_c, -0.14)
for x in np.sort(rng.uniform(-20, W + 20, 11)):
    h = rng.uniform(170, 255)
    fv.pine(x, 1345 + rng.uniform(-10, 14), h, pm if rng.random() < 0.6 else tone(pm, 0.07), tiers=3, lift=3)
snap('hill_mid')

# ------------------------------------------------------------ 6 laka (zlota) z kepkami i kamykami
MEADOW = '#d4b457'
fv.land([(-60, 1420), (380, 1396), (860, 1428), (1400, 1404)], tone(MEADOW, -0.12), lift=9, shadow=0.38)   # cien rowu przy lesie
fv.land([(-60, 1452), (420, 1432), (900, 1460), (1400, 1440)], MEADOW, lift=9, shadow=0.3)
fv.dashes((0, 1500, W, 1700), [tone(MEADOW, 0.22), tone(MEADOW, -0.14)], n=34, seed=4, horizon=1432)
for x, y, h in ((300, 1620, 34), (760, 1568, 24), (1060, 1650, 30), (520, 1700, 36), (200, 1480, 20), (1180, 1500, 18)):
    fv.tuft(x, y, h, tone(PINE, 0.1))
for x, y, r_ in ((640, 1650, 10), (990, 1590, 8), (160, 1600, 7)):
    fv.pebble(x, y, r_, tone(MEADOW, -0.3))
for x, y in ((240, 1560), (330, 1650), (470, 1500), (560, 1610), (690, 1520), (860, 1640), (930, 1540), (1010, 1610), (400, 1700), (1120, 1560), (170, 1700), (620, 1690)):
    hh = rng.uniform(22, 34)
    fv.fill(fv.capsule((x, y), (x + rng.uniform(-4, 4), y - hh), 1.6), tone(PINE, 0.05), texture=0)
    col = ['#fff1d4', '#ef7f8e', '#fff1d4', '#f7a65c'][int(rng.integers(0, 4))]
    for k in range(5):
        a = np.radians(90 + 72 * k)
        fv.fill(fv.circle(x + 5.5 * np.cos(a), y - hh - 5.5 * np.sin(a), 4.2), col, texture=0)
    fv.fill(fv.circle(x, y - hh, 3.4), '#d9962f', texture=0)
snap('ground')

# ------------------------------------------------------------ 7 pierwszy plan: pas trawy, krzak (za nim wyjrzy lis), duze sosny w ramie
FRONT = '#a2ae52'
fv.land([(-60, 1690), (420, 1664), (900, 1696), (1400, 1672)], FRONT, lift=10, shadow=0.34)
for x, y, h in ((140, 1790, 44), (480, 1830, 52), (1000, 1810, 46), (1230, 1760, 38)):
    fv.tuft(x, y, h, tone(PINE, 0.0))
fv.fill(fv.rect(-100, 1800, W + 100, H + 100), tone(FRONT, -0.14), lift=8, shadow=0.3)      # dol kadru
# krzak (za nim wyjrzy lis): dwa okregi + ciemniejsza sciana od strony przeciwnej do swiatla
bx, by, br = X(760), 1738, 112
fv.fill(fv.circle(bx + 78, by + 14, br * 0.74), tone(PINE, -0.3), lift=6, shadow=0.34)
bush = fv.circle(bx, by + 24, br)
fv.fill(bush, tone(PINE, -0.1), lift=8, shadow=0.38)
fv.fill(bush - bush.moved(-br * 0.16, -br * 0.2), tone(PINE, -0.28), texture=0)
PINEF = tone(PINE, -0.12)
fv.pine(X(-5), 1880, 900, PINEF, tiers=4, width=0.40, lift=7, trunk='#5f4238')
fv.pine(X(1105), 1900, 1020, tone(PINE, -0.2), tiers=4, width=0.40, lift=7, trunk='#5f4238')
snap('front')

# ------------------------------------------------------------ warstwy RGBA (roznica kolejnych etapow)
meta = []
prev = None
for name, img in snaps:
    if prev is None:
        a = np.ones(img.shape[:2], np.float32)
    else:
        d = np.abs(img - prev).max(-1)
        a = np.clip(d * 40, 0, 1)
    rgba = np.dstack([np.clip(img, 0, 1), a])
    Image.fromarray((rgba * 255 + 0.5).astype(np.uint8), 'RGBA').save(os.path.join(OUT, f'{name}.png'))
    meta.append(name)
    prev = img
open(os.path.join(OUT, 'order.txt'), 'w').write('\n'.join(meta))

# podglad zlozony (+ziarno jak w render())
img = snaps[-1][1] * (1 + 0.011 * fv._grain)[..., None]
Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)).crop((M, 0, M + 1080, H)).save(os.path.join(HERE, 'preview.png'))
print('gotowe', f'{time.time() - t0:.1f}s')
