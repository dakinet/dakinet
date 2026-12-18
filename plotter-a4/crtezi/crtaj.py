#!/usr/bin/env python3
"""Crteži A4 plotera (izvor istine za mere). Pokretanje: python3 crtaj.py -> PNG + SVG u istom folderu.
Sve mere u mm. Koordinatni sistem sklopa: X udesno, Y unazad, Z nagore; (0,0,0) = prednji levi
ugao rama na gornjoj površini osnovne ploče."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch

OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["svg.fonttype"] = "none"

# ---------------------------------------------------------------- mere sklopa
RAM_X, RAM_Y = 460, 400          # spoljne mere rama od profila 2020
PLOCA = (-70, 0, 600, 400)       # osnovna ploča x0, y0, š, d (debljina 18)
SINA_Y = (60, 360)               # MGN12 300 mm na bočnim profilima
SINA_X = (30, 430)               # MGN12 400 mm na prednjoj strani mosta
BLOK_L, BLOK_S, BLOK_H = 45.4, 27, 13   # MGN12H
GY = 215                         # prikazani položaj mosta (osa profila mosta)
CX = 230                         # prikazani položaj kolica olovke
PEN_OFF = 58                     # osa olovke je 58 mm ispred ose mosta
RAD = (75, 30, 310, 230)         # radno polje (soft limit): x0, y0, X, Y
A4 = (81.5, 40, 297, 210)        # papir A4 položeno
YM_Y, YI_Y, Y_OSA_Z = 379, 15, 23  # Y motor / zatezač / visina ose remenica
YB_X = -10                       # ravan Y kaiša (levo); desno RAM_X+11

C = dict(prof="#d9dde2", sina="#7f9fc4", blok="#3f6fa8", motor="#4a4a4a", print="#f2a65a",
         kais="#111111", papir="#ffffff", ploca="#e9dcc3", pen="#c62828", sol="#8e6bbf",
         rem="#b0b0b0", el="#2e7d32")


class View:
    def __init__(self, ax, ox, oy, s):
        self.ax, self.ox, self.oy, self.s = ax, ox, oy, s

    def p(self, a, b):
        return self.ox + a * self.s, self.oy + b * self.s

    def rect(self, a, b, w, h, fc="none", ec="k", lw=0.6, z=2, ls="-", hatch=None, alpha=1):
        x, y = self.p(a, b)
        self.ax.add_patch(Rectangle((x, y), w * self.s, h * self.s, fc=fc, ec=ec, lw=lw, zorder=z,
                                    ls=ls, hatch=hatch, alpha=alpha))

    def circ(self, a, b, r, fc="none", ec="k", lw=0.6, z=3):
        self.ax.add_patch(Circle(self.p(a, b), r * self.s, fc=fc, ec=ec, lw=lw, zorder=z))

    def line(self, pts, c="k", lw=0.6, ls="-", z=3):
        xs, ys = zip(*[self.p(a, b) for a, b in pts])
        self.ax.plot(xs, ys, color=c, lw=lw, ls=ls, zorder=z, solid_capstyle="butt")

    def poly(self, pts, fc="none", ec="k", lw=0.6, z=3):
        self.ax.add_patch(Polygon([self.p(a, b) for a, b in pts], closed=True, fc=fc, ec=ec, lw=lw, zorder=z))

    def text(self, a, b, t, fs=6, ha="center", va="center", rot=0, c="k", z=9, bg=None):
        x, y = self.p(a, b)
        bbox = dict(fc=bg, ec="none", pad=0.6) if bg else None
        self.ax.text(x, y, t, fontsize=fs, ha=ha, va=va, rotation=rot, color=c, zorder=z, bbox=bbox)

    def dim_h(self, a1, a2, b, off, t=None, fs=5.5):
        """Vodoravna kota između a1 i a2, kotna linija pomerena za off (mm lista) od b."""
        x1, y = self.p(a1, b)
        x2, _ = self.p(a2, b)
        yd = y + off
        for x in (x1, x2):
            self.ax.plot([x, x], [y, yd + (1.2 if off > 0 else -1.2)], color="#444", lw=0.3, zorder=8)
        self.ax.add_patch(FancyArrowPatch((x1, yd), (x2, yd), arrowstyle="<|-|>", mutation_scale=4,
                                          lw=0.35, color="#444", zorder=8, shrinkA=0, shrinkB=0))
        self.ax.text((x1 + x2) / 2, yd + 0.6, t or f"{abs(a2 - a1):g}", fontsize=fs, ha="center",
                     va="bottom", zorder=9, color="#111")

    def dim_v(self, b1, b2, a, off, t=None, fs=5.5):
        x, y1 = self.p(a, b1)
        _, y2 = self.p(a, b2)
        xd = x + off
        for y in (y1, y2):
            self.ax.plot([x, xd + (1.2 if off > 0 else -1.2)], [y, y], color="#444", lw=0.3, zorder=8)
        self.ax.add_patch(FancyArrowPatch((xd, y1), (xd, y2), arrowstyle="<|-|>", mutation_scale=4,
                                          lw=0.35, color="#444", zorder=8, shrinkA=0, shrinkB=0))
        self.ax.text(xd - 0.6, (y1 + y2) / 2, t or f"{abs(b2 - b1):g}", fontsize=fs, ha="right",
                     va="center", rotation=90, zorder=9, color="#111")

    def balon(self, a, b, n, da, db):
        """Pozicioni broj: krug na (a,b)+(da,db) u mm lista, sa pokaznom linijom."""
        x, y = self.p(a, b)
        xb, yb = x + da, y + db
        self.ax.plot([x, xb], [y, yb], color="k", lw=0.35, zorder=10)
        self.ax.add_patch(Circle((x, y), 0.5, fc="k", ec="k", zorder=10))
        self.ax.add_patch(Circle((xb, yb), 3.1, fc="white", ec="k", lw=0.5, zorder=11))
        self.ax.text(xb, yb, str(n), fontsize=6, ha="center", va="center", zorder=12, weight="bold")


def list_(w, h, naslov, broj):
    fig = plt.figure(figsize=(w / 25.4, h / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((5, 5), w - 10, h - 10, fc="none", ec="k", lw=1))
    # zaglavlje
    ax.add_patch(Rectangle((w - 135, 5), 130, 22, fc="white", ec="k", lw=0.8, zorder=20))
    ax.plot([w - 135, w - 5], [16, 16], color="k", lw=0.4, zorder=21)
    ax.plot([w - 35, w - 35], [5, 27], color="k", lw=0.4, zorder=21)
    ax.text(w - 132, 21.5, naslov, fontsize=8.5, weight="bold", va="center", zorder=22)
    ax.text(w - 132, 10.5, "Ploter A4 sa hemijskom olovkom i elektromagnetom · mere u mm · v0.1 (koncept, nije sagrađeno)",
            fontsize=4.6, va="center", zorder=22)
    ax.text(w - 20, 21.5, broj, fontsize=8.5, weight="bold", ha="center", va="center", zorder=22)
    ax.text(w - 20, 10.5, "2026-12-18", fontsize=5.5, ha="center", va="center", zorder=22)
    return fig, ax


def snimi(fig, ime):
    fig.savefig(os.path.join(OUT, ime + ".png"), dpi=200)
    fig.savefig(os.path.join(OUT, ime + ".svg"))
    plt.close(fig)


# ================================================================ LIST 1: sklop
def list1():
    fig, ax = list_(520, 340, "LIST 1 – Sklop: tlocrt, pogled spreda, bočni pogled (1 : 2,5)", "1 / 6")
    s = 0.4

    # ------------------------------------------------------------ TLOCRT (X-Y)
    T = View(ax, 82, 38, s)
    ax.text(52, 209, "TLOCRT (pogled odozgo)", fontsize=7.5, weight="bold")
    T.rect(*PLOCA, fc=C["ploca"], lw=0.8, z=1)
    T.rect(0, 0, 20, RAM_Y, fc=C["prof"])
    T.rect(RAM_X - 20, 0, 20, RAM_Y, fc=C["prof"])
    T.rect(20, 0, RAM_X - 40, 20, fc=C["prof"])
    T.rect(20, RAM_Y - 20, RAM_X - 40, 20, fc=C["prof"])
    # papir + radno polje
    T.rect(*A4, fc=C["papir"], ec="#1565c0", lw=0.9, z=2)
    T.text(A4[0] + A4[2] / 2, A4[1] + 52, "PAPIR A4 (položeno)\n297 × 210", fs=6.5, c="#1565c0")
    T.rect(*RAD, ec="#c62828", ls=(0, (5, 3)), lw=0.7, z=3)
    T.text(RAD[0] + RAD[2] - 3, RAD[1] + RAD[3] - 7, "radno polje 310 × 230 (soft limit)", fs=5, c="#c62828", ha="right")
    T.circ(RAD[0], RAD[1], 4, fc="#c62828", ec="#c62828", z=6)
    T.text(RAD[0] - 6, RAD[1] - 1, "HOME\nX0 Y0", fs=5, c="#c62828", ha="right")
    # Y šine i blokovi
    for xc in (10, RAM_X - 10):
        T.rect(xc - 6, SINA_Y[0], 12, SINA_Y[1] - SINA_Y[0], fc=C["sina"], z=3)
    # Y pogon: motori, remenice, kaiševi
    for sgn, x0 in ((-1, 0), (1, RAM_X)):
        xb = x0 + sgn * 10
        T.line([(xb, YI_Y), (xb, YM_Y)], c=C["kais"], lw=1.6, z=4)
        m0 = x0 + sgn * 28
        T.rect(min(m0, m0 + sgn * 40), YM_Y - 21, 40, 42, fc=C["motor"], z=5)
        T.rect(min(x0 + sgn * 23, x0 + sgn * 28), YM_Y - 25, 5, 50, fc=C["print"], z=5)
        T.rect(min(x0 + sgn * 6, x0 + sgn * 22), YM_Y - 6.4, 16, 12.8, fc=C["rem"], z=6)
        T.rect(min(x0 + sgn * 6, x0 + sgn * 16), YI_Y - 6.4, 10, 12.8, fc=C["rem"], z=6)
        T.rect(min(x0, x0 + sgn * 20), YI_Y - 12, 20, 24, fc=C["print"], z=5, alpha=0.85)
    # most: krajnje ploče, profil, X šina
    for x0 in (-22, RAM_X - 38):
        T.rect(x0, GY - 30, 60, 60, fc=C["print"], z=5)
    T.rect(38, GY - 10, 22, 40, fc=C["print"], z=5)
    T.rect(RAM_X - 60, GY - 10, 22, 40, fc=C["print"], z=5)
    T.rect(0, GY - 10, RAM_X, 20, fc=C["prof"], z=6, lw=0.8)
    T.rect(SINA_X[0], GY - 18, SINA_X[1] - SINA_X[0], 8, fc=C["sina"], z=6)
    # X kaiš iznad mosta
    for dy in (-6.4, 6.4):
        T.line([(10, GY + dy), (RAM_X - 10, GY + dy)], c=C["kais"], lw=1.2, z=8)
    T.circ(10, GY, 6.4, fc=C["rem"], z=9)
    T.rect(RAM_X - 31, GY - 21, 42, 42, fc=C["motor"], z=9, alpha=0.92)
    T.circ(RAM_X - 10, GY, 6.4, fc=C["rem"], z=10)
    T.text(RAM_X - 10, GY + 14, "M-X", fs=5, c="w", z=11)
    T.text(-46, YM_Y, "M-Y1", fs=5, c="w", z=11)
    T.text(RAM_X + 46, YM_Y, "M-Y2", fs=5, c="w", z=11)
    # kolica i nosač olovke
    T.rect(CX - BLOK_L / 2, GY - 23, BLOK_L, 13, fc=C["blok"], z=7)
    T.rect(CX - 30, GY - 28, 60, 5, fc=C["print"], z=7)
    T.rect(CX - 25, GY - 28 - 38, 50, 38, fc=C["print"], z=7, alpha=0.9)
    T.rect(CX - 8, GY - 28 - 18, 16, 14, fc=C["sol"], z=8)
    T.circ(CX, GY - PEN_OFF, 5, fc=C["pen"], z=9)
    # krajnji prekidači
    T.rect(34, GY - 26, 12, 8, fc=C["el"], z=9)
    T.rect(22, 44, 8, 14, fc=C["el"], z=9)
    T.text(40, GY - 34, "KP-X", fs=4.5, c=C["el"])
    T.text(34, 64, "KP-Y", fs=4.5, c=C["el"], ha="left")
    # strelice kretanja
    for (a1, b1, a2, b2, t) in ((CX + 45, GY - 48, CX + 105, GY - 48, "X"), (150, GY + 22, 150, GY + 70, "Y")):
        ax.add_patch(FancyArrowPatch(T.p(a1, b1), T.p(a2, b2), arrowstyle="<|-|>", mutation_scale=8, lw=1.1,
                                     color="#c62828", zorder=12))
        T.text((a1 + a2) / 2 + (0 if t == "X" else 9), (b1 + b2) / 2 + (7 if t == "X" else 0), t, fs=8, c="#c62828")
    # kote
    T.dim_h(0, RAM_X, 0, -9, "460 (ram)")
    T.dim_h(-70, 530, 0, -17, "600 (osnovna ploča)")
    T.dim_h(A4[0], A4[0] + 297, A4[1], 5, "297")
    T.dim_v(A4[1], A4[1] + 210, A4[0], 9, "210")
    T.dim_h(RAD[0], RAD[0] + RAD[2], RAD[1] + RAD[3], 4, "310 (hod X)")
    T.dim_v(RAD[1], RAD[1] + RAD[3], RAD[0] + RAD[2], 9, "230 (hod Y)")
    T.dim_v(0, RAM_Y, -70, -6, "400")
    T.dim_v(SINA_Y[0], SINA_Y[1], RAM_X, 40, "šina Y 300")
    T.dim_h(SINA_X[0], SINA_X[1], GY + 30, 17, "šina X 400")
    T.dim_h(10, RAM_X - 10, RAM_Y, 5, "440 (razmak Y šina)")
    T.dim_v(GY - PEN_OFF, GY, CX - 40, -5, "58")
    # baloni
    T.balon(-55, 60, 1, -12, -8)
    T.balon(10, 120, 2, -30, 0)
    T.balon(300, 390, 3, 10, 14)
    T.balon(120, GY + 4, 4, -6, 26)
    T.balon(RAM_X - 10, 300, 5, 38, 6)
    T.balon(330, GY - 14, 6, 10, -34)
    T.balon(-56, YM_Y + 6, 7, -16, -4)
    T.balon(RAM_X - 14, GY - 16, 7, 40, -14)
    T.balon(-14, YM_Y - 4, 8, -30, -16)
    T.balon(-11, YI_Y, 9, -22, 10)
    T.balon(-11, 180, 10, -22, 6)
    T.balon(60, GY + 6.4, 10, -8, 34)
    T.balon(RAM_X + 16, GY - 24, 11, 34, -22)
    T.balon(CX + 20, GY - 55, 12, 26, -26)
    T.balon(26, 48, 13, -34, 14)

    # ------------------------------------------------------------ POGLED SPREDA (X-Z)
    F = View(ax, 82, 238, s)
    ax.text(52, 322, "POGLED SPREDA", fontsize=7.5, weight="bold")
    F.rect(-70, -18, 600, 18, fc=C["ploca"], lw=0.8)
    F.rect(20, 0, RAM_X - 40, 20, fc=C["prof"])
    for x0 in (0, RAM_X - 20):
        F.rect(x0, 0, 20, 20, fc=C["prof"], lw=0.9, z=4)
        F.rect(x0 + 4, 20, 12, 8, fc=C["sina"], z=4)
        F.rect(x0 - 3.5, 23, 27, 10, fc=C["blok"], z=5)
    for x0 in (-22, RAM_X - 60):
        F.rect(x0, 33, 82, 5, fc=C["print"], z=5)
    F.rect(0, 38, RAM_X, 20, fc=C["prof"], lw=0.8, z=4)
    F.rect(SINA_X[0], 42, 400, 12, fc=C["sina"], z=5)
    for sgn, x0 in ((-1, 0), (1, RAM_X)):
        m0 = x0 + sgn * 28
        F.rect(min(m0, m0 + sgn * 40), 2, 40, 42, fc=C["motor"], z=5)
        F.rect(min(x0 + sgn * 23, x0 + sgn * 28), 0, 5, 46, fc=C["print"], z=5)
        F.rect(min(x0 + sgn * 6, x0 + sgn * 22), Y_OSA_Z - 6.4, 16, 12.8, fc=C["rem"], z=6)
        F.rect(min(x0 + sgn * 8, x0 + sgn * 14), 27, 6, 6, fc=C["print"], z=7)   # stezaljka kaiša
    # X pogon
    F.line([(10, 68), (RAM_X - 10, 68)], c=C["kais"], lw=1.6, z=6)
    F.rect(1, 63.5, 18, 9, fc=C["rem"], z=7)
    F.rect(RAM_X - 18, 63.5, 16, 16, fc=C["rem"], z=7)
    F.rect(RAM_X - 34, 81, 48, 5, fc=C["print"], z=7)
    F.rect(RAM_X - 34, 38, 5, 43, fc=C["print"], z=3)
    F.rect(RAM_X + 9, 38, 5, 43, fc=C["print"], z=3)
    F.rect(RAM_X - 31, 86, 42, 40, fc=C["motor"], z=7)
    F.text(RAM_X - 10, 104, "M-X", fs=5, c="w")
    F.text(-46, 21, "M-Y1", fs=5, c="w")
    F.text(RAM_X + 46, 21, "M-Y2", fs=5, c="w")
    # kolica olovke
    F.rect(CX - 30, 20, 60, 108, fc=C["print"], z=8)
    F.rect(CX - 25, 38, 50, 30, fc="#e08a3c", z=9)
    F.rect(CX - 8, 96, 16, 30, fc=C["sol"], z=9)
    F.rect(CX - 5, 8, 10, 132, fc=C["pen"], z=10)
    F.poly([(CX - 5, 8), (CX + 5, 8), (CX, 0)], fc=C["pen"], z=10)
    F.line([(A4[0], 0.6), (A4[0] + 297, 0.6)], c="#1565c0", lw=1.4, z=6)
    F.text(A4[0] + 40, -9, "papir", fs=5, c="#1565c0")
    F.dim_v(0, 58, RAM_X + 70, 8, "58")
    F.dim_v(0, 140, -70, -6, "≈140")
    F.dim_h(-68, RAM_X + 68, 140, 8, "596 (preko motora)")
    F.balon(CX + 20, 110, 12, 22, 14)
    F.balon(200, -9, 1, -10, -9)
    F.balon(120, 48, 6, -6, 26)
    F.balon(60, 66, 10, -6, 20)

    # ------------------------------------------------------------ BOČNI POGLED (Y-Z), sprava
    B = View(ax, 330, 238, s)
    ax.text(326, 322, "BOČNI POGLED (sdesna; prednja strana je levo)", fontsize=7.5, weight="bold")
    B.rect(0, -18, RAM_Y, 18, fc=C["ploca"], lw=0.8)
    B.rect(0, 0, RAM_Y, 20, fc=C["prof"])
    B.rect(SINA_Y[0], 20, 300, 8, fc=C["sina"])
    B.rect(GY - BLOK_L / 2, 23, BLOK_L, 10, fc=C["blok"], z=4)
    B.rect(GY - 30, 33, 60, 5, fc=C["print"], z=4)
    # Y pogon
    B.rect(YM_Y - 21, 2, 42, 42, fc=C["motor"], z=3, alpha=0.55)
    B.circ(YM_Y, Y_OSA_Z, 6.4, fc=C["rem"], z=6)
    B.circ(YI_Y, Y_OSA_Z, 6.4, fc=C["rem"], z=6)
    for dz in (-6.4, 6.4):
        B.line([(YI_Y, Y_OSA_Z + dz), (YM_Y, Y_OSA_Z + dz)], c=C["kais"], lw=1.1, z=5)
    B.rect(GY - 8, 27, 16, 6, fc=C["print"], z=7)
    B.text(YM_Y, 36, "M-Y", fs=5, c="w", z=8)
    # most u preseku
    B.rect(GY - 10, 38, 20, 20, fc=C["prof"], lw=0.9, z=5)
    B.line([(GY - 10, 38), (GY + 10, 58)], lw=0.3, z=6)
    B.line([(GY - 10, 58), (GY + 10, 38)], lw=0.3, z=6)
    B.rect(GY - 18, 42, 8, 12, fc=C["sina"], z=5)
    B.rect(GY - 23, 34.5, 10, 27, fc=C["blok"], z=6)
    B.rect(GY - 28, 20, 5, 108, fc=C["print"], z=6)
    B.rect(GY - 28, 61, 26, 13, fc=C["print"], z=5)      # ruka sa stezaljkom X kaiša
    B.rect(GY - 7.1, 64.5, 1.4, 6, fc=C["kais"], z=7)
    B.rect(GY + 5.7, 64.5, 1.4, 6, fc=C["kais"], z=7)
    B.rect(GY - 21, 86, 42, 40, fc=C["motor"], z=4, alpha=0.55)
    B.text(GY, 104, "M-X", fs=5, c="w", z=8)
    # nosač olovke
    B.rect(GY - 50, 22, 22, 10, fc=C["print"], z=6)
    B.rect(GY - 50, 84, 22, 10, fc=C["print"], z=6)
    B.rect(GY - 43, 22, 6, 72, fc=C["rem"], z=5)
    B.rect(GY - 66, 38, 38, 30, fc="#e08a3c", z=7)
    B.rect(GY - 46, 96, 14, 30, fc=C["sol"], z=7)
    B.rect(GY - PEN_OFF - 5, 8, 10, 132, fc=C["pen"], z=8)
    B.poly([(GY - PEN_OFF - 5, 8), (GY - PEN_OFF + 5, 8), (GY - PEN_OFF, 0)], fc=C["pen"], z=8)
    B.line([(A4[1], 0.6), (A4[1] + 210, 0.6)], c="#1565c0", lw=1.4, z=6)
    B.dim_h(0, RAM_Y, -18, -7, "400")
    B.dim_h(GY - PEN_OFF, GY, 140, 5, "58")
    B.dim_h(SINA_Y[0], SINA_Y[1], -18, -15, "šina Y 300 (hod mosta 254, koristi se 230)")
    B.dim_v(0, 20, RAM_Y, 8, "20")
    B.balon(100, 10, 2, -8, -22)
    B.balon(300, 24, 5, 4, 22)
    B.balon(GY + 6, 50, 4, 26, 4)
    B.balon(YM_Y + 12, 12, 7, 14, 22)
    B.balon(90, Y_OSA_Z + 6.4, 10, -14, 20)
    B.balon(GY - 60, 55, 12, -30, 34)
    B.balon(YI_Y, Y_OSA_Z, 9, -12, 24)

    # ------------------------------------------------------------ legenda pozicija
    poz = [
        ("1", "Osnovna ploča 600×400×18 (iverica/šperploča)"),
        ("2", "Al profil 20×20, L = 400 – bočni, 2 kom"),
        ("3", "Al profil 20×20, L = 420 – poprečni, 2 kom"),
        ("4", "Al profil 20×20, L = 460 – most, 1 kom"),
        ("5", "Linearna šina MGN12 300 mm + klizač MGN12H (osa Y), 2 kom"),
        ("6", "Linearna šina MGN12 400 mm + klizač MGN12H (osa X), 1 kom"),
        ("7", "Koračni motor NEMA17 (42×42×40, 1,8°), 3 kom"),
        ("8", "Remenica GT2 20 zuba, otvor 5 mm, 3 kom"),
        ("9", "Zatezni točkić GT2 20 zuba sa ležajem, 3 kom"),
        ("10", "Zupčasti kaiš GT2, širina 6 mm, ukupno 3 m"),
        ("11", "Krajnja ploča mosta 82×60×5, L-oblik (štampana ili Al), 2 kom"),
        ("12", "Nosač olovke sa elektromagnetom – vidi LIST 2"),
        ("13", "Krajnji prekidač (mikroprekidač), 2 kom: KP-X, KP-Y"),
    ]
    x0, y0 = 330, 196
    ax.text(x0, y0 + 6, "POZICIJE", fontsize=7.5, weight="bold")
    for i, (n, t) in enumerate(poz):
        y = y0 - i * 8.2
        ax.add_patch(Circle((x0 + 3, y), 3.1, fc="white", ec="k", lw=0.5))
        ax.text(x0 + 3, y, n, fontsize=6, ha="center", va="center", weight="bold")
        ax.text(x0 + 9, y, t, fontsize=6, va="center")
    ax.text(x0, 78, "Kinematika: klasični portal (kartezijanski). Osa Y – most na dve šine, po jedan motor sa svake strane\n"
            "(oba na Y izlazu, drugi preko „A“ kloniranja na CNC shield-u). Osa X – kolica olovke na šini mosta.\n"
            "GT2 kaiš + remenica 20 z → 40 mm po obrtaju; sa 1/16 mikrokoraka 80 koraka/mm (0,0125 mm).\n"
            "Osa „Z“ ne postoji: olovku diže elektromagnet (uključen = podignuta), spušta je sopstvena težina.",
            fontsize=5.6, va="top", linespacing=1.5)
    snimi(fig, "list1_sklop")


# ================================================================ LIST 2: nosač olovke
def nosac_bocno(V, z0, ukljucen):
    """Bočni presek nosača; u = rastojanje ispred lica ploče kolica, z0 = podizanje klizača."""
    V.rect(-45, -12, 97, 12, fc=C["ploca"], z=1)
    V.line([(-45, 0.4), (52, 0.4)], c="#1565c0", lw=1.6, z=4)
    # most, šina, klizač, ploča
    V.rect(-38, 38, 20, 20, fc=C["prof"], lw=0.9)
    V.line([(-38, 38), (-18, 58)], lw=0.3)
    V.line([(-38, 58), (-18, 38)], lw=0.3)
    V.rect(-18, 42, 8, 12, fc=C["sina"])
    V.rect(-15, 34.5, 10, 27, fc=C["blok"], z=4)
    V.rect(-5, 20, 5, 108, fc=C["print"], z=4)
    V.rect(-31, 61, 26, 13, fc=C["print"], z=3)
    V.rect(-22.1, 64.5, 1.4, 6, fc=C["kais"], z=5)
    # blokovi i šipke
    V.rect(0, 22, 22, 10, fc=C["print"], z=4)
    V.rect(0, 84, 22, 10, fc=C["print"], z=4)
    V.rect(9, 22, 6, 72, fc=C["rem"], z=5)
    # klizač sa LM6UU i stezaljkom olovke
    V.rect(2, z0 + 38, 20, 30, fc="#e08a3c", z=6)
    V.rect(6, z0 + 43.5, 12, 19, fc="#cfd8dc", z=7, hatch="////", lw=0.4)
    V.rect(22, z0 + 38, 16, 30, fc="#e08a3c", z=6)
    V.rect(38, z0 + 50, 10, 6, fc=C["motor"], z=7)
    V.rect(48, z0 + 47, 4, 12, fc=C["motor"], z=7)
    # olovka
    V.rect(25, z0 + 8, 10, 132, fc=C["pen"], z=8, alpha=0.9)
    V.poly([(25, z0 + 8), (35, z0 + 8), (30, z0)], fc=C["pen"], z=8)
    # elektromagnet: telo, klip, kuka
    V.rect(4, 96, 14, 30, fc=C["sol"], z=6)
    V.rect(6, 99, 10, 24, fc="#c9b6e6", z=7, hatch="xxxx", lw=0.3)
    kz = 86 if ukljucen else 80          # donji kraj klipa (hod 6 mm)
    V.rect(8, kz, 6, 96 - kz + 4, fc="#9e9e9e", z=8)
    V.rect(8, 126, 6, (4 if ukljucen else 0) + 3, fc="#9e9e9e", z=8)
    V.rect(6.5, 129 + (4 if ukljucen else 0), 9, 1.5, fc="k", z=9)     # odstojnik/osigurač hoda
    hk = kz - 10                          # kraj kuke: 2 mm ispod ušice kada je isključen
    V.rect(17, z0 + 68, 4, 7, fc="#e08a3c", z=9)       # stubić ušice na klizaču
    V.rect(9, z0 + 72, 12, 3, fc="#e08a3c", z=9)       # ušica (donja ivica na z0+72), kuka prolazi kroz otvor
    V.line([(11, kz), (11, hk), (15.5, hk)], c="k", lw=1.5, z=10)
    return kz


def list2():
    fig, ax = list_(420, 297, "LIST 2 – Nosač olovke sa elektromagnetom (1,3 : 1)", "2 / 6")
    s = 1.3
    # A: olovka spuštena
    A = View(ax, 85, 82, s)
    ax.text(18, 280, "A – CRTANJE: elektromagnet ISKLJUČEN (M5)", fontsize=8, weight="bold")
    ax.text(18, 274, "olovka leži na papiru sopstvenom težinom; kuka ima 2 mm zazora", fontsize=6)
    nosac_bocno(A, 0, False)
    A.line([(16, 71), (-38, 79)], lw=0.35, z=12)
    A.text(-39, 79, "zazor 2 mm", fs=6, ha="right")
    A.line([(-9, 37), (-38, 12)], lw=0.35, z=12)
    A.text(-39, 10, "klizač MGN12H\n(osa X)", fs=5.5, ha="right")
    A.text(-41, 48, "most\n20×20", fs=5.5, ha="center")
    A.balon(11, 112, 1, -52, 16)
    A.balon(19, 89, 2, -58, 16)
    A.balon(11, 76, 3, 60, 40)
    A.balon(3, 27, 4, -30, -30)
    A.balon(12, 35, 5, 55, -22)
    A.balon(12, 53, 6, -52, -70)
    A.balon(30, 62, 7, 46, 22)
    A.balon(50, 53, 8, 26, -12)
    A.balon(30, 120, 9, 40, 12)
    A.balon(-2, 120, 10, -34, 26)
    A.balon(-28, 66, 11, -24, -11)
    A.balon(11, 130, 12, 20, 22)
    A.dim_h(0, 30, 140, 6, "30", fs=6)
    

    # B: olovka podignuta
    Bv = View(ax, 228, 82, s)
    ax.text(178, 280, "B – PRAZAN HOD: elektromagnet UKLJUČEN (M3)", fontsize=8, weight="bold")
    ax.text(178, 274, "klip se uvlači 6 mm: 2 mm zazor + 4 mm podizanja olovke", fontsize=6)
    nosac_bocno(Bv, 4, True)
    Bv.dim_v(0, 4, 30, 30, "4", fs=6.5)
    ax.add_patch(FancyArrowPatch(Bv.p(-8, 100), Bv.p(-8, 116), arrowstyle="-|>", mutation_scale=10, lw=1.4,
                                 color="#c62828", zorder=15))
    Bv.text(-8, 94, "F", fs=8, c="#c62828", z=16)

    # C: pogled spreda
    Cv = View(ax, 352, 82, s)
    ax.text(306, 280, "C – POGLED SPREDA", fontsize=8, weight="bold")
    Cv.rect(-40, -12, 80, 12, fc=C["ploca"], z=1)
    Cv.line([(-40, 0.4), (40, 0.4)], c="#1565c0", lw=1.6, z=4)
    Cv.rect(-30, 20, 60, 108, fc=C["print"], z=2)
    for x in (-15, 15):
        Cv.rect(x - 3, 22, 6, 72, fc=C["rem"], z=4)
    Cv.rect(-25, 22, 50, 10, fc=C["print"], z=5)
    Cv.rect(-25, 84, 50, 10, fc=C["print"], z=5)
    Cv.rect(-25, 38, 50, 30, fc="#e08a3c", z=5)
    for x in (-15, 15):
        Cv.rect(x - 6, 43.5, 12, 19, fc="#cfd8dc", z=6, hatch="////", lw=0.4)
    Cv.rect(-8, 96, 16, 30, fc=C["sol"], z=5)
    Cv.rect(-3, 80, 6, 16, fc="#9e9e9e", z=6)
    Cv.rect(-5, 8, 10, 132, fc=C["pen"], z=8, alpha=0.75)
    Cv.poly([(-5, 8), (5, 8), (0, 0)], fc=C["pen"], z=8)
    for x, z in ((-24, 110), (24, 110), (-24, 26), (24, 26)):
        Cv.circ(x, z, 1.6, fc="w", z=9)
    Cv.dim_h(-30, 30, 128, 6, "60", fs=6)
    Cv.dim_h(-15, 15, 140, 12, "30 (razmak šipki)", fs=6)
    Cv.dim_v(20, 128, 30, 9, "108", fs=6)

    poz = [
        ("1", "Elektromagnet push-pull 12 V, tip JF-0530B (hod 10 mm, ograničen na 6 mm)"),
        ("2", "Gornji držač šipki (štampan), sa otvorom Ø8 za klip"),
        ("3", "Kuka od čelične žice Ø1,2 – veza klip → ušica klizača, zazor 2 mm"),
        ("4", "Donji držač šipki (štampan)"),
        ("5", "Vođice: brušena šipka Ø6 × 72, 2 kom"),
        ("6", "Linearni ležaj LM6UU (Ø6/Ø12 × 19), 2 kom, u klizaču"),
        ("7", "Klizač sa V-žlebom za olovku Ø8–12 (štampan); po potrebi teg 20–50 g"),
        ("8", "Vijak M4 sa krilnom glavom + matica – stezanje olovke"),
        ("9", "Hemijska / gel olovka"),
        ("10", "Ploča kolica 60×108×5 – na klizač MGN12H (4× M3×8 upuštena)"),
        ("11", "Ruka sa stezaljkom X kaiša (preko mosta)"),
        ("12", "Odstojnik na repu klipa – ograničava izvlačenje (hod) na 6 mm"),
    ]
    for i, (n, t) in enumerate(poz):
        col, row = divmod(i, 6)
        x, y = 16 + col * 134, 55 - row * 6.6
        ax.add_patch(Circle((x + 3, y), 2.7, fc="white", ec="k", lw=0.5, zorder=30))
        ax.text(x + 3, y, n, fontsize=5.4, ha="center", va="center", weight="bold", zorder=31)
        ax.text(x + 8, y, t, fontsize=5.6, va="center", zorder=31)
    snimi(fig, "list2_nosac_olovke")


# ================================================================ LIST 3: elektrika
def list3():
    fig, ax = list_(420, 297, "LIST 3 – Električna šema povezivanja (blok šema)", "3 / 6")

    def box(x, y, w, h, t, fc="#eef3f8", fs=6.5):
        ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec="k", lw=0.8, zorder=3))
        ax.text(x + w / 2, y + h / 2, t, fontsize=fs, ha="center", va="center", zorder=4)

    def wire(pts, c="k", lw=1.0, t=None, tp=None, ha="center"):
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=c, lw=lw, zorder=2, solid_joinstyle="miter")
        if t:
            ax.text(tp[0], tp[1], t, fontsize=5.3, ha=ha, va="bottom", color=c, zorder=5)

    R, K, G, Bc = "#c62828", "#111111", "#2e7d32", "#1565c0"
    box(20, 232, 70, 34, "Napajanje\n12 V DC / 5 A\n(adapter ili LED trafo)", fc="#fde9c9")
    box(20, 150, 70, 34, "Računar\nUGS / LaserGRBL\n(G-kod preko USB)", fc="#e8f5e9")
    # CNC shield
    ax.add_patch(Rectangle((140, 118), 150, 150, fc="#f6f8fb", ec="k", lw=1.2, zorder=1))
    ax.text(215, 262, "Arduino UNO + CNC Shield V3 (firmver GRBL 1.1)", fontsize=7, weight="bold", ha="center")
    box(150, 218, 38, 32, "Drajver X\nA4988\n1/16", fc="#dbe7f5")
    box(196, 218, 38, 32, "Drajver Y\nA4988\n1/16", fc="#dbe7f5")
    box(242, 218, 38, 32, "Drajver A\n= klon Y\n(2 džampera)", fc="#dbe7f5")
    box(150, 180, 60, 22, "Klema 12–36 V\n(+ / –)", fc="#fde9c9", fs=5.8)
    box(150, 150, 60, 20, "USB (UNO)", fc="#e8f5e9", fs=5.8)
    box(226, 176, 54, 14, "X–  (D9) / GND", fs=5.5)
    box(226, 158, 54, 14, "Y–  (D10) / GND", fs=5.5)
    box(226, 126, 54, 22, "pin „Z+“ = D11\n(PWM vretena u GRBL 1.1)", fc="#ffe0e0", fs=5.3)
    box(150, 124, 60, 16, "džamperi M0 M1 M2\n= svi stavljeni (1/16)", fs=5.0)
    # motori
    box(320, 236, 44, 22, "M-X\nNEMA17", fc="#cfcfcf")
    box(320, 208, 44, 22, "M-Y1\nNEMA17", fc="#cfcfcf")
    box(320, 176, 44, 26, "M-Y2 NEMA17\n(utikač okrenut\n= obrnut smer)", fc="#cfcfcf", fs=5.3)
    wire([(169, 250), (169, 256), (310, 256), (310, 247), (320, 247)], c=Bc, t="4 žice (2B 2A 1A 1B)", tp=(240, 257))
    wire([(215, 218), (215, 212), (296, 212), (296, 219), (320, 219)], c=Bc)
    wire([(261, 218), (261, 206), (302, 206), (302, 189), (320, 189)], c=Bc)
    # napajanje
    wire([(90, 256), (120, 256), (120, 196), (150, 196)], c=R, lw=1.4, t="+12 V", tp=(105, 257))
    wire([(90, 240), (112, 240), (112, 186), (150, 186)], c=K, lw=1.4, t="GND", tp=(101, 241))
    wire([(90, 166), (128, 166), (128, 160), (150, 160)], c=G, lw=1.2, t="USB", tp=(105, 167))
    # krajnji prekidači
    box(320, 148, 60, 14, "KP-X  (C–NO)  mikroprekidač", fc="#e8f5e9", fs=5.3)
    box(320, 128, 60, 14, "KP-Y  (C–NO)  mikroprekidač", fc="#e8f5e9", fs=5.3)
    wire([(280, 183), (308, 183), (308, 155), (320, 155)], c=G, t="2 žice", tp=(312, 184))
    wire([(280, 165), (300, 165), (300, 135), (320, 135)], c=G)

    # ---------------- stepen za elektromagnet
    ax.add_patch(Rectangle((60, 34), 290, 74, fc="#fffdf5", ec="k", lw=0.8, ls="--", zorder=1))
    ax.text(64, 102.5, "Stepen za elektromagnet (na komadu probne pločice ili gotov MOSFET modul)", fontsize=6.5, weight="bold")
    wire([(120, 196), (120, 110), (36, 110), (36, 96), (250, 96), (250, 84)], c=R, lw=1.4, t="+12 V", tp=(80, 97))
    box(233, 70, 34, 14, "Elektromagnet\n12 V", fc="#e3d8f5", fs=5.5)
    wire([(250, 70), (250, 60)], c=K, lw=1.2)
    wire([(250, 90), (296, 90), (296, 80)], c=K)
    ax.add_patch(Polygon([(291, 73), (301, 73), (296, 80)], fc="k", zorder=5))
    ax.plot([291, 301], [80, 80], color="k", lw=1.2, zorder=5)
    wire([(296, 73), (296, 64), (250, 64)], c=K)
    ax.text(304, 77, "D1  1N5819 (ili 1N4007)\nkatoda na +12 V", fontsize=5.3, va="center")
    box(232, 40, 36, 20, "Q1  IRLZ44N\n(logic-level\nN-MOSFET)", fc="#dbe7f5", fs=5.3)
    ax.text(252, 61, "D", fontsize=5.3, va="bottom")
    ax.text(229, 50, "G", fontsize=5.3, va="bottom", ha="right", color=Bc)
    ax.text(271, 45, "S", fontsize=5.3, va="bottom")
    # masa
    wire([(112, 186), (112, 114), (30, 114), (30, 30), (300, 30), (300, 44), (268, 44)], c=K, lw=1.4)
    ax.text(60, 25.5, "GND – zajednička masa napajanja, CNC shield-a i MOSFET-a", fontsize=5.3, va="bottom")
    # gejt
    wire([(253, 126), (253, 114), (130, 114), (130, 49), (150, 49)], c=Bc, lw=1.1, t="D11 (PWM 0–5 V)", tp=(190, 115))
    box(150, 44, 30, 10, "R1  220 Ω", fs=5.5)
    wire([(180, 49), (232, 49)], c=Bc, lw=1.1)
    box(196, 35.5, 24, 8, "R2 10 kΩ", fs=5.2)
    wire([(208, 49), (208, 43.5)], c=Bc)
    wire([(208, 35.5), (208, 30)], c=K)
    ax.plot([208], [49], "o", color=Bc, ms=3, zorder=6)
    ax.plot([250, 250, 208], [90, 64, 30], "o", color="k", ms=3, zorder=6)

    ax.text(20, 136, "M3 S1000 → olovka GORE (pun napon ~0,1 s)\nM3 S400 → držanje (~40 % PWM, manje grejanja)\n"
            "M5 → olovka DOLE (bez struje)", fontsize=5.6, va="top", linespacing=1.5,
            bbox=dict(fc="#fff3e0", ec="#e65100", lw=0.6, pad=2.5))
    ax.text(300, 118, "Vref drajvera A4988 (Rs = 0,1 Ω): 0,64 V → 0,8 A po fazi.\n"
            "Pre uključenja 12 V proveri orijentaciju drajvera (EN pin).\n"
            "Motor nikad ne otkačinjati pod naponom.", fontsize=5.4, va="top", linespacing=1.5)
    snimi(fig, "list3_elektrika")


if __name__ == "__main__":
    list1()
    list2()
    list3()
    import crtaj_detalji
    crtaj_detalji.sve()
    print("OK")
