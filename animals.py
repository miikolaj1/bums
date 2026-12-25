"""Zwierzeta w stylu FlatVector (te same maski: elipsy, kapsuly, wielokaty), animowane szkieletem.
Kazda funkcja rysuje jedna klatke do Sprite (RGBA, premultiplied) w lokalnych wspolrzednych:
x w prawo, y w dol, (0, 0) = punkt styku z ziemia. Zwroty: w prawo. Lustro robi wywolujacy."""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'skill', 'lib'))
from flatvector import FlatVector, hexc, tone, mix

_FV = {}


class Sprite:
    def __init__(self, W=760, H=760, ox=380, oy=640, s=1.0):
        key = (W, H)
        if key not in _FV: _FV[key] = FlatVector(W, H, seed=3)
        self.fv = _FV[key]
        self.W, self.H, self.ox, self.oy, self.s = W, H, ox, oy, s
        self.buf = np.zeros((H, W, 4), np.float32)           # premultiplied RGBA
        self.xf = None                                       # (kat_deg, (px, py)) obrot grupy (glowa)

    def P(self, p):
        x, y = p
        if self.xf:
            a, (px, py) = self.xf
            c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a))
            dx, dy = x - px, y - py
            x, y = px + dx * c + dy * s_, py - dx * s_ + dy * c      # kat dodatni = w lewo (przeciwnie do zegara)
        return (self.ox + x * self.s, self.oy + y * self.s)

    def rot(self, deg): return deg + (self.xf[0] if self.xf else 0)

    # --- ksztalty
    def poly(self, pts, round=0): return self.fv.poly([self.P(p) for p in pts], round=np.asarray(round) * self.s if np.ndim(round) else round * self.s)
    def ellipse(self, cx, cy, rx, ry=None, rot=0):
        ry = rx if ry is None else ry
        px, py = self.P((cx, cy))
        return self.fv.ellipse(px, py, rx * self.s, ry * self.s, rot=-self.rot(rot))   # rot > 0 = w lewo (jak w P)
    def capsule(self, p0, p1, r0, r1=None):
        r1 = r0 if r1 is None else r1
        return self.fv.capsule(self.P(p0), self.P(p1), r0 * self.s, r1 * self.s)
    def chain(self, pts, r0, r1):
        """lamana z kapsul o malejacym promieniu (rogi, ogon)"""
        m = None
        n = len(pts) - 1
        for i in range(n):
            a = r0 + (r1 - r0) * i / n; b = r0 + (r1 - r0) * (i + 1) / n
            c = self.capsule(pts[i], pts[i + 1], a, b)
            m = c if m is None else (m | c)
        return m

    # --- malowanie (over, premultiplied)
    def paint(self, mask, colour, alpha=1.0):
        if mask is None: return mask
        fv = self.fv
        x0, y0, x1, y1 = max(mask.x0, 0), max(mask.y0, 0), min(mask.x1, self.W), min(mask.y1, self.H)
        if x1 <= x0 or y1 <= y0: return mask
        a = (mask.a[y0 - mask.y0:y1 - mask.y0, x0 - mask.x0:x1 - mask.x0] * alpha)[..., None]
        c = np.asarray(hexc(colour) if isinstance(colour, str) else colour, np.float32)
        reg = self.buf[y0:y1, x0:x1]
        reg[..., :3] = c * a + reg[..., :3] * (1 - a)
        reg[..., 3:] = a + reg[..., 3:] * (1 - a)
        return mask


# ======================================================================= JELEN
FUR, FUR_D, BELLY, LEG, LEG_D, HOOF = '#bb7a42', '#8e532e', '#efd7aa', '#80502f', '#5e3b24', '#35262a'
ANT, ANT_D, WHITE, EYE = '#f0deb8', '#cdb68a', '#fff4de', '#2a1d22'
A_STR, D_DUTY = 50.0, 0.62                      # amplituda kroku, udzial fazy podporu
HIP_Y = 158.0
L1, L2 = 84.0, 88.0


def smooth(u): return u * u * (3 - 2 * u)


def foot(pn, lk=1.0):
    """pn = faza cyklu [0,1): (przesuniecie stopy wzgledem biodra, uniesienie)"""
    pn %= 1.0
    if pn < D_DUTY:                                          # podpor: stopa stoi w miejscu wzgledem ziemi
        u = pn / D_DUTY
        return A_STR - 2 * A_STR * u, 0.0
    u = (pn - D_DUTY) / (1 - D_DUTY)                         # przenoszenie: wymach do przodu z lukiem
    return -A_STR + 2 * A_STR * smooth(u), 30.0 * np.sin(np.pi * u) * lk


def ik(hip, ft, bend):
    """dwa segmenty L1, L2: kolano; bend=+1 zgiecie do przodu (+x), -1 do tylu"""
    hx, hy = hip; fx, fy = ft
    dx, dy = fx - hx, fy - hy
    d = max(1e-3, np.hypot(dx, dy))
    d = min(d, L1 + L2 - 0.5)
    a = (L1 * L1 - L2 * L2 + d * d) / (2 * d)
    h = np.sqrt(max(0.0, L1 * L1 - a * a))
    ux, uy = dx / np.hypot(dx, dy), dy / np.hypot(dx, dy)
    nx, ny = -uy, ux
    if nx * bend < 0: nx, ny = -nx, -ny
    return (hx + ux * a + nx * h, hy + uy * a + ny * h)


def draw_leg(sp, hip, pn, bend, col_up, col_lo, front, lk=1.0):
    off, lift = foot(pn, lk)
    ft = (hip[0] + off, -lift)
    kn = ik(hip, ft, bend)
    sp.paint(sp.capsule(hip, kn, 23 if front else 26, 13), col_up)
    sp.paint(sp.capsule(kn, (ft[0], ft[1] - 9), 12.5, 8.2), col_lo)
    hf = sp.poly([(ft[0] - 9, ft[1] - 14), (ft[0] + 10, ft[1] - 14), (ft[0] + 14, ft[1] + 1), (ft[0] - 12, ft[1] + 1)], round=3)
    sp.paint(hf, HOOF)


def draw_deer(sp, t_cycle, speed01=1.0, head_up=0.0, ear=0.0, blink=0.0, look=0.0):
    """t_cycle: faza kroku (liczba cykli, ciagla); speed01: 0 = stoi; head_up 0..1 podniesiona glowa"""
    pn = t_cycle
    bob = (3.2 * np.sin(4 * np.pi * pn)) * speed01
    hy = -bob
    # cien pod zwierzeciem (plaska elipsa)
    sp.paint(sp.ellipse(-4, 4, 138, 13), '#6b4b2a', 0.28)
    # nogi dalsze (ciemniejsze): tylna prawa, przednia prawa
    draw_leg(sp, (-84, -HIP_Y + hy), pn + 0.5, -1, tone(LEG, -0.2), LEG_D, False, speed01)
    draw_leg(sp, (64, -HIP_Y + hy), pn + 0.75, +1, tone(LEG, -0.2), LEG_D, True, speed01)
    # ogon
    sp.paint(sp.poly([(-126, -222 + hy), (-148, -205 + hy), (-128, -194 + hy)], round=7), WHITE)
    # tulow
    body = (sp.ellipse(0, -192 + hy, 114, 50, rot=1) | sp.ellipse(54, -188 + hy, 62, 55) | sp.ellipse(-72, -194 + hy, 56, 52))
    sp.paint(body, FUR)
    sp.paint(body & sp.ellipse(-4, -150 + hy, 118, 24), BELLY)                       # jasny brzuch
    sp.paint(body - body.moved(-10 * sp.s, -15 * sp.s), FUR_D, 0.9)                  # cien od strony przeciwnej do swiatla
    sp.paint(sp.ellipse(-118, -198 + hy, 15, 24, rot=-8), WHITE)                     # biale lusterko
    for (sx, sy, r_) in ((-60, -226, 5), (-20, -236, 4.6), (22, -234, 5), (62, -226, 4.4), (-90, -214, 4), (-2, -220, 4), (40, -213, 3.8)):
        sp.paint(sp.ellipse(sx, sy + hy, r_ * 1.15, r_), BELLY, 0.85)                # plamki
    # szyja i glowa
    neck_top = (136 + 8 * head_up + 4 * look, -268 - 34 * head_up + hy)
    neck = sp.capsule((78, -204 + hy), neck_top, 37, 25)
    sp.paint(neck, FUR)
    sp.paint(neck - neck.moved(-9 * sp.s, -9 * sp.s), FUR_D, 0.9)
    hx, hyy = neck_top[0] + 24, neck_top[1] - 10
    sp.xf = (-(8 - 10 * head_up) + 4 * np.sin(2 * np.pi * pn + .6) * speed01, neck_top)   # glowa opuszczona / uniesiona (+nod)
    head = sp.ellipse(hx, hyy, 40, 23, rot=-16)
    snout = sp.capsule((hx + 26, hyy + 6), (hx + 66, hyy + 14), 17, 12)
    sp.paint(head | snout, FUR)
    sp.paint((head | snout) & sp.ellipse(hx + 34, hyy + 20, 44, 13, rot=-10), BELLY)
    sp.paint(sp.ellipse(hx + 71, hyy + 14, 8.5, 7), HOOF)                               # nos
    # uszy (dalsze ciemniejsze, bliższe z ruchem)
    e1 = 18 * ear
    sp.paint(sp.ellipse(hx - 10, hyy - 32, 10, 25, rot=-28 - e1 * 0.4), tone(FUR_D, -0.05))
    sp.paint(sp.ellipse(hx - 22, hyy - 28, 11, 27, rot=-48 + e1), FUR)
    sp.paint(sp.ellipse(hx - 22, hyy - 28, 5.5, 18, rot=-48 + e1), '#e9b88c', 0.9)
    # rogi
    bx, by = hx - 8, hyy - 14
    for dx, dy, col in ((-13, 3, ANT_D), (0, 0, ANT)):
        o = lambda p: (bx + dx + p[0] * 0.8, by + dy + p[1] * 0.8)
        beam = [o(p) for p in ((0, 0), (-24, -46), (-18, -98), (12, -144))]
        sp.paint(sp.chain(beam, 7.2, 3.2), col)
        for a_, b_ in (((-24, -46), (20, -72)), ((-18, -98), (24, -120)), ((-18, -98), (-54, -134)),
                       ((12, -144), (-10, -176)), ((12, -144), (44, -170))):
            sp.paint(sp.chain([o(a_), o(b_)], 5.2, 2.2), col)
    # oko
    ex, ey = hx + 19, hyy - 4
    sp.paint(sp.ellipse(ex, ey, 5.4, max(0.8, 5.4 * (1 - blink))), EYE)
    if blink < 0.6: sp.paint(sp.ellipse(ex + 1.6, ey - 1.8, 1.7, 1.7), WHITE)
    sp.xf = None
    # nogi blizsze (jasniejsze, na wierzchu): tylna lewa, przednia lewa
    draw_leg(sp, (-84, -HIP_Y + hy), pn + 0.0, -1, FUR, LEG, False, speed01)
    draw_leg(sp, (64, -HIP_Y + hy), pn + 0.25, +1, FUR, LEG, True, speed01)


# ======================================================================= LIS (wyglada zza krzaka)
FOX, FOX_D, FOX_L, DARK = '#e9742b', '#bf511d', '#f3a05a', '#33232b'


def draw_fox(sp, tilt=0.0, ear=0.0, blink=0.0, look=0.0, breathe=0.0):
    """glowa i klatka piersiowa lisa w profilu (zwrot w prawo), (0,0) = srodek czaszki; dol ukryty za krzakiem"""
    by = 2.0 * breathe
    chest = sp.capsule((-26, 150 + by), (-10, 40 + by), 62, 42)
    sp.paint(chest, FOX)
    sp.paint(chest - chest.moved(-12 * sp.s, -10 * sp.s), FOX_D, 0.9)
    sp.paint(chest & sp.ellipse(26, 92 + by, 34, 70, rot=6), '#fbeed6')                         # biala krawatka
    sp.xf = (tilt, (-6, 40 + by))
    head = sp.ellipse(0, 0 + by, 62, 48, rot=0)
    snout = sp.capsule((34 + 4 * look, 8 + by), (118 + 4 * look, 27 + by), 30, 12)
    ruff = sp.poly([(-58, 0 + by), (-46, 70 + by), (-12, 46 + by), (14, 58 + by), (24, 30 + by)], round=[8, 4, 6, 4, 8])
    face = head | snout | ruff
    sp.paint(face, FOX)
    lower = sp.poly([(-90, 30 + by), (-30, 14 + by), (40, 20 + by), (140, 26 + by), (140, 140 + by), (-90, 140 + by)])
    sp.paint(face - face.moved(-8 * sp.s, -7 * sp.s), FOX_D, 0.5)
    sp.paint(face & lower, '#fbeed6')
    sp.paint(sp.ellipse(123 + 4 * look, 26 + by, 11, 9), DARK)                                    # nos
    sp.paint(sp.ellipse(121 + 4 * look, 23 + by, 3.4, 2.6), '#6b5560', 0.7)
    # uszy: duze trojkaty (dalsze ciemniejsze)
    e = 10 * ear
    sp.paint(sp.poly([(-4, -36 + by), (-20 + e, -122 + by), (42, -54 + by)], round=[5, 7, 5]), FOX_D)
    sp.paint(sp.poly([(-48, -26 + by), (-70 + e * 1.4, -122 + by), (6, -50 + by)], round=[5, 8, 5]), FOX)
    sp.paint(sp.poly([(-40, -36 + by), (-60 + e * 1.4, -104 + by), (-6, -52 + by)], round=[3, 6, 3]), DARK, 0.92)
    # oko
    ex, ey = 48 + 3 * look, -6 + by
    sp.paint(sp.ellipse(ex, ey, 9.5, max(1.0, 6.8 * (1 - blink)), rot=-14), DARK)
    if blink < 0.6: sp.paint(sp.ellipse(ex + 2.6, ey - 2.4, 2.4, 2.4), '#fff4de')
    # brew
    sp.paint(sp.capsule((38, -26 + by), (60, -28 + by), 2.4, 2.4), tone(FOX_D, -0.3), 0.9)
    sp.xf = None


# ======================================================================= PTAKI
BIRD = '#59407a'


def draw_bird(sp, f, col=BIRD):
    """f = +1 skrzydla w gorze ... -1 w dole; ptak widziany z przodu/tylu: V skrzydel"""
    for sgn in (-1, 1):
        sh = (sgn * 4, -2)
        el = (sgn * 34, -2 - 24 * f)
        tip = (sgn * 78, 8 - 56 * f)
        back = (sgn * 56, 6 - 36 * f + 6)
        mid = (sgn * 30, 13 - 16 * f)
        sp.paint(sp.poly([sh, el, tip, back, mid, (sgn * 5, 9)], round=[3, 4, 2, 3, 3, 3]), col)
    sp.paint(sp.ellipse(0, 4, 11, 15, rot=0), col)
    sp.paint(sp.poly([(-5, 14), (5, 14), (0, 30)], round=2), col)


if __name__ == '__main__':
    # arkusz probny: jelen w 6 fazach, lis w 4 pozach, ptak w 4 fazach
    from PIL import Image
    tiles = []
    for pn in (0.0, 0.16, 0.33, 0.5, 0.66, 0.83):
        sp = Sprite(760, 640, 380, 560, s=0.78); draw_deer(sp, pn, 1.0, head_up=0.1)
        tiles.append(sp.buf[..., :3] + (1 - sp.buf[..., 3:]) * hexc('#f7be9b'))
    row1 = np.concatenate(tiles[:3], 1); row2 = np.concatenate(tiles[3:], 1)
    Image.fromarray((np.clip(np.concatenate([row1, row2], 0), 0, 1) * 255).astype(np.uint8)).save(os.path.join(HERE, 'sheet_deer.png'))
    tiles = []
    for kw in (dict(), dict(tilt=8, ear=1, blink=0), dict(tilt=-6, blink=1, look=1), dict(tilt=4, ear=-1)):
        sp = Sprite(420, 420, 190, 150, s=1.0); draw_fox(sp, **kw)
        tiles.append(sp.buf[..., :3] + (1 - sp.buf[..., 3:]) * hexc('#d4b457'))
    for f in (1, 0.3, -0.4, -1):
        sp = Sprite(420, 420, 210, 190, s=1.0); draw_bird(sp, f)
        tiles.append(sp.buf[..., :3] + (1 - sp.buf[..., 3:]) * hexc('#f1a68b'))
    r1 = np.concatenate(tiles[:4], 1); r2 = np.concatenate(tiles[4:], 1)
    Image.fromarray((np.clip(np.concatenate([r1, r2], 0), 0, 1) * 255).astype(np.uint8)).save(os.path.join(HERE, 'sheet_fox_bird.png'))
    print('ok')
