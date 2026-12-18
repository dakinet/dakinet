#!/usr/bin/env python3
"""Detalji mehanike A4 plotera: ram/osnova/šine (list 4), pogon Y (list 5), pogon X (list 6).
Poziva se iz crtaj.py (python3 crtaj.py). Mere i koordinatni sistem su isti kao u crtaj.py."""
import sys
from matplotlib.patches import Circle
m = sys.modules.get("__main__")
if m is not None and hasattr(m, "View") and hasattr(m, "list_"):
    cr = m
else:
    import crtaj as cr
View, list_, snimi, C = cr.View, cr.list_, cr.snimi, cr.C
GY, RAM_X, RAM_Y, ZY = cr.GY, cr.RAM_X, cr.RAM_Y, cr.Y_OSA_Z
NUT, STEEL, WOOD = "#37474f", "#9e9e9e", "#8d6e63"


def opis(V, a, b, dx, dy, t, fs=5.6):
    x, y = V.p(a, b)
    V.ax.plot([x, x + dx], [y, y + dy], color="k", lw=0.35, zorder=14)
    V.ax.add_patch(Circle((x, y), 0.45, fc="k", ec="k", zorder=14))
    V.ax.text(x + dx + (0.8 if dx >= 0 else -0.8), y + dy, t, fontsize=fs, va="center",
              ha="left" if dx >= 0 else "right", zorder=15, linespacing=1.25,
              bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.85))


def profil(V, x, z):
    """Presek profila 20x20 (stilizovano: žleb 6 mm, šupljina 11x4,2, centralna rupa)."""
    V.rect(x, z, 20, 20, fc=C["prof"], lw=0.9, z=3)
    for (a, b, w, h) in ((7, 0, 6, 1.8), (4.5, 1.8, 11, 4.2), (7, 18.2, 6, 1.8), (4.5, 14, 11, 4.2),
                         (0, 7, 1.8, 6), (1.8, 4.5, 4.2, 11), (18.2, 7, 1.8, 6), (14, 4.5, 4.2, 11)):
        V.rect(x + a, z + b, w, h, fc="white", lw=0.3, z=4)
    V.circ(x + 10, z + 10, 2.1, fc="white", lw=0.4, z=4)


def naslov(ax, x, y, t, pod=None):
    ax.text(x, y, t, fontsize=7.5, weight="bold")
    if pod:
        ax.text(x, y - 5, pod, fontsize=5.6)


# ================================================================ LIST 4
def list4():
    fig, ax = list_(540, 297, "LIST 4 – Ram, osnovna ploča i pričvršćivanje šina", "4 / 6")
    # ---------------- plan bušenja 1:2,5
    P = View(ax, 60, 100, 0.4)
    naslov(ax, 16, 280, "PLAN: osnovna ploča, ram i šine Y (1 : 2,5)",
           "koordinate rupa od prednjeg levog ugla RAMA (0,0); ploča prelazi ram po 70 mm levo i desno")
    P.rect(-70, 0, 600, 400, fc=C["ploca"], lw=0.8, z=1)
    P.rect(0, 0, 20, 400, fc=C["prof"]); P.rect(440, 0, 20, 400, fc=C["prof"])
    P.rect(20, 0, 420, 20, fc=C["prof"]); P.rect(20, 380, 420, 20, fc=C["prof"])
    for xc in (10, 450):
        P.rect(xc - 6, 60, 12, 300, fc=C["sina"], z=3)
        for k in range(12):
            y = 72.5 + 25 * k
            P.circ(xc, y, 2.2, fc="k" if k in (0, 2, 4, 6, 7, 9, 11) else "white", lw=0.3, z=5)
    m5 = [(10, 40), (10, 200), (10, 360), (450, 40), (450, 200), (450, 360), (120, 10), (340, 10), (120, 390), (340, 390)]
    for (x, y) in m5:
        P.circ(x, y, 5, fc="#c62828", ec="k", z=6)
    for (x, y, sx, sy) in ((20, 20, 1, 1), (440, 20, -1, 1), (20, 380, 1, -1), (440, 380, -1, -1)):
        P.poly([(x, y), (x + sx * 20, y), (x, y + sy * 20)], fc="#ffb300", z=6)
    for sgn, x0 in ((-1, 0), (1, 460)):
        a = min(x0, x0 + sgn * 28)
        P.rect(a, 350, 28, 50, fc=C["print"], z=2, alpha=0.8)
        P.rect(min(x0 + sgn * 28, x0 + sgn * 68), 358, 40, 42, ec="#555", ls="--", z=2)
        P.rect(min(x0, x0 + sgn * 45), 2, 45, 26, fc=C["print"], z=2, alpha=0.8)
        for (dx, y) in ((12, 356), (12, 394), (36, 8), (36, 22)):
            xx, yy = P.p(x0 + sgn * dx, y)
            ax.plot(xx, yy, "x", color=WOOD, ms=3.5, mew=1.0, zorder=7)
    P.text(-49, 340, "nosač\nM-Y1", fs=4.8); P.text(-48, 38, "viljuška\nzatezača", fs=4.8)
    P.dim_h(0, 10, 0, -6, "10", fs=5); P.dim_h(0, 120, 0, -12, "120"); P.dim_h(0, 340, 0, -18, "340")
    P.dim_h(0, 450, 0, -24, "450"); P.dim_h(-70, 530, 0, -31, "600")
    P.dim_v(0, 40, 530, 6, "40"); P.dim_v(0, 200, 530, 13, "200"); P.dim_v(0, 360, 530, 20, "360")
    P.dim_v(0, 400, 530, 27, "400")
    P.dim_v(0, 60, -70, -5, "60", fs=5); P.dim_v(60, 360, -70, -5, "šina 300")
    P.text(230, 200, "radni prostor\n(papir A4)", fs=6, c="#888")
    lx, ly = 16, 60
    for i, (col, mk, t) in enumerate((
            ("#c62828", "o", "10× rupa Ø5,5 kroz ploču + upuštanje Ø12×4 odozdo → vijak M5×20 u T-maticu donjeg žleba profila"),
            ("k", "o", "vijak M3×8 + T-matica M3: 7 po šini (obe krajnje rupe + svaka druga); bele rupe ostaju prazne"),
            ("#ffb300", "^", "4× ugaonik 20×20 u unutrašnjim uglovima rama: po 2× M5×8 + T-matica M5"),
            (WOOD, "x", "šraf za drvo 4×16 (nosači Y motora i viljuške zatezača) – vidi LIST 5"))):
        ax.plot(lx + 2, ly - i * 6, mk, color=col, ms=4.5, mec="k" if mk != "x" else col, mew=0.6 if mk != "x" else 1.1)
        ax.text(lx + 6, ly - i * 6, t, fontsize=5.6, va="center")
    ax.text(lx, 33, "Redosled: 1) sastavi ram na ravnoj ploči, ugaonike stegni tek kad su dijagonale jednake (±0,5 mm).  "
            "2) ram stegni stegama na ploču, kroz žlebove obeleži\n10 rupa, izbuši, upusti odozdo, pritegni M5×20.  "
            "3) leva šina Y: ubaci 7 T-matica M3 u gornji žleb, šinu centriraj (po 4 mm od ivica profila – šablon ili\n"
            "pomično merilo), pritegni od sredine ka krajevima.  4) desna šina: vijke samo lako pritegni, montiraj most, "
            "provuci ga 5–6 puta celom dužinom, pa pritegni\nvijak po vijak dok je most pored tog vijka.  "
            "5) na kraju stavi 4 gumene nožice ispod ploče.",
            fontsize=5.4, va="top", linespacing=1.5)

    # ---------------- presek A-A
    S = View(ax, 392, 176, 1.3)
    naslov(ax, 318, 280, "PRESEK A–A (levi bočni profil, 1,3 : 1)", "pogled spreda, u ravni ose mosta")
    S.rect(-34, -18, 104, 18, fc=C["ploca"], z=1)
    S.rect(4, -18, 12, 4, fc="white", lw=0.4, z=2)
    S.rect(7.25, -14, 5.5, 14, fc="white", lw=0.3, z=2)
    S.rect(5.25, -17.75, 9.5, 2.75, fc=NUT, z=5); S.rect(4.5, -15, 11, 1, fc=STEEL, z=5)
    S.rect(7.5, -14, 5, 19, fc=STEEL, z=5)
    profil(S, 0, 0)
    S.rect(5, 1.8, 10, 4, fc=NUT, z=6)
    S.rect(5, 14, 10, 4, fc=NUT, z=6)
    S.rect(-3.5, 23, 27, 10, fc=C["blok"], z=5)
    S.rect(4, 20, 12, 8, fc=C["sina"], z=6)
    S.rect(7.25, 23.5, 5.5, 3, fc="k", z=7); S.rect(8.5, 15.5, 3, 8, fc=STEEL, z=7)
    S.rect(-22, 33, 82, 5, fc=C["print"], z=6)
    for x in (0, 20):
        S.poly([(x - 3, 38), (x + 3, 38), (x + 1.5, 36.3), (x - 1.5, 36.3)], fc="k", z=8)
        S.rect(x - 1.5, 30, 3, 6.3, fc=STEEL, z=8)
    S.rect(0, 38, 70, 20, fc=C["prof"], z=4)
    S.line([(0, 39.8), (70, 39.8)], lw=0.3); S.line([(0, 44), (70, 44)], lw=0.3)
    for x in (30, 50):
        S.rect(x - 5, 39.8, 10, 4, fc=NUT, z=7)
        S.rect(x - 2.5, 33, 5, 10, fc=STEEL, z=7)
        S.rect(x - 4.75, 30.25, 9.5, 2.75, fc=NUT, z=7)
    S.rect(-16, 26, 12, 7, fc="#e08a3c", z=7)
    S.rect(-13, ZY + 5.7, 6, 1.4, fc="k", z=8); S.rect(-13, ZY - 7.1, 6, 1.4, fc="k", z=8)
    opis(S, 55, 50, 6, 14, "most: profil 20×20")
    opis(S, 50, 31.5, 14, -9, "2× M5×10 odozdo\n+ T-matica M5 u donjem\nžlebu mosta")
    opis(S, -18, 35.5, -4, 16, "krajnja ploča\nmosta, 5 mm")
    opis(S, 0, 37.5, -16, 26, "4× M3×8 upuštena\nu klizač (raster 20×20)\nNE duži vijak!")
    opis(S, 22, 30, 34, 4, "klizač MGN12H")
    opis(S, 16, 24, 30, -6, "šina MGN12 (12×8)")
    opis(S, 10, 25, 36, -14, "M3×8 imbus + T-matica M3")
    opis(S, 18, 10, 28, -8, "bočni profil 20×20")
    opis(S, 10, 3.8, 36, -8, "T-matica M5")
    opis(S, 10, -8, 36, -4, "M5×20 poluokrugla glava\n+ podloška, upuštanje Ø12×4")
    opis(S, -10, ZY + 6.4, -22, -8, "Y kaiš: gornja grana\nu stezaljci ispod ploče")
    opis(S, -10, ZY - 6.4, -22, -12, "donja (povratna) grana")
    opis(S, -30, -9, 4, -14, "osnovna ploča 18 mm")
    S.dim_h(0, 20, -18, -5, "20", fs=5.5)
    S.dim_v(0, 38, 70, 5, "38", fs=5.5)

    # ---------------- ugao rama
    U = View(ax, 345, 40, 1.3)
    naslov(ax, 318, 122, "DETALJ: ugao rama (odozgo, 1,3 : 1)")
    U.rect(0, 0, 20, 58, fc=C["prof"]); U.rect(20, 0, 55, 20, fc=C["prof"])
    U.line([(20, 0), (20, 20)], lw=0.9)
    U.poly([(20, 20), (40, 20), (40, 23), (23, 40), (20, 40)], fc="#ffb300", z=5)
    U.circ(31, 20, 0, ); U.rect(27, 16.5, 8, 5, fc=NUT, z=6); U.rect(16.5, 27, 5, 8, fc=NUT, z=6)
    opis(U, 28, 30, 22, 14, "ugaonik 20×20 (Al liv)")
    opis(U, 31, 18.5, 26, -8, "M5×8 + T-matica M5\n(u unutrašnji žleb)")
    opis(U, 10, 50, 22, 10, "bočni profil L = 400 (ide celom dužinom)")
    opis(U, 60, 10, 6, -12, "poprečni profil L = 420\n(čeono između bočnih)")
    snimi(fig, "list4_ram_i_sine")


# ================================================================ LIST 5
def list5():
    fig, ax = list_(420, 297, "LIST 5 – Pogon ose Y: motor, remenica, zatezač, kaiš", "5 / 6")
    # ---------------- bočni izgled
    E = View(ax, 60, 232, 0.6)
    naslov(ax, 16, 280, "BOČNI IZGLED POGONA Y (leva strana, spolja; 1 : 1,67)", None)
    E.rect(0, -18, 400, 18, fc=C["ploca"], z=1)
    E.rect(0, 0, 400, 20, fc=C["prof"], z=2)
    E.rect(60, 20, 300, 8, fc=C["sina"], z=2)
    E.rect(GY - 22.7, 23, 45.4, 10, fc=C["blok"], z=3)
    E.rect(GY - 30, 33, 60, 5, fc=C["print"], z=4)
    E.rect(GY - 10, 38, 20, 20, fc=C["prof"], lw=0.9, z=4)
    E.rect(358, 2, 42, 42, ec="#333", ls="--", lw=0.7, z=5)
    E.rect(350, 0, 50, 46, fc=C["print"], z=2, alpha=0.5)
    E.circ(379, ZY, 8, fc=C["rem"], z=6); E.circ(379, ZY, 2.5, fc="k", z=7)
    E.circ(15, ZY, 9, fc=C["rem"], z=6); E.circ(15, ZY, 2.5, fc="k", z=7)
    E.rect(2, 0, 26, 34, fc=C["print"], z=2, alpha=0.5)
    for dz in (-6.4, 6.4):
        E.line([(15, ZY + dz), (379, ZY + dz)], c="k", lw=1.3, z=5)
    E.rect(GY - 20, 26, 40, 7, fc="#e08a3c", z=7)
    opis(E, 379, ZY, 8, 26, "remenica GT2 20z na osovini motora M-Y")
    opis(E, 15, ZY, -8, 26, "zatezni točkić\nGT2 20z")
    opis(E, GY, 29, -30, 22, "stezaljka kaiša ispod krajnje ploče")
    opis(E, 150, ZY - 6.4, 0, -22, "donja (povratna) grana – slobodna")
    opis(E, 300, ZY + 6.4, 6, 24, "gornja grana – vuče most")
    E.dim_h(15, 379, -18, -6, "364 (osno rastojanje; zatezanje ±4 pomeranjem viljuške)")
    E.dim_v(0, ZY, 400, 6, f"{ZY}", fs=5.5)
    ax.text(310, 262, "Dužina kaiša po strani:\n2 × 364 + 40 (obuhvat) + 2 × 25 (krajevi)\n≈ 820 mm → seci 850 mm", fontsize=5.8,
            va="top", linespacing=1.5, bbox=dict(fc="#fff3e0", ec="#e65100", lw=0.6, pad=2.5))

    # ---------------- presek B-B motor
    B = View(ax, 122, 100, 1.3)
    naslov(ax, 16, 196, "PRESEK B–B: nosač motora Y (pogled spreda, 1,3 : 1)")
    B.rect(-76, -18, 100, 18, fc=C["ploca"], z=1)
    profil(B, 0, 0)
    B.rect(4, 20, 12, 8, fc=C["sina"], z=4)
    B.rect(-68, 2, 40, 42, fc=C["motor"], z=3)
    B.rect(-28, 0, 5, 46, fc=C["print"], z=4)
    B.rect(-23, 0, 23, 4, fc=C["print"], z=4)
    B.rect(-28, ZY - 11, 2, 22, fc="#666", z=5)                      # centrirni venac Ø22 u otvoru nosača
    B.rect(-28, ZY - 2.5, 24, 5, fc=STEEL, z=6)                       # osovina Ø5 × 24
    B.rect(-22, ZY - 8, 7.5, 16, fc=C["rem"], z=7)                   # glavčina
    B.rect(-14.5, ZY - 8, 1, 16, fc=C["rem"], z=7); B.rect(-7, ZY - 8, 1, 16, fc=C["rem"], z=7)
    B.rect(-13.5, ZY - 6.1, 6.5, 12.2, fc="#d0d0d0", z=7, hatch="||||", lw=0.3)
    B.rect(-19.5, ZY + 8, 3, 2.5, fc="k", z=8)                        # uvrtni vijak
    for dz in (-7.1, 5.7):
        B.rect(-13.2, ZY + dz, 6, 1.4, fc="k", z=9)
    for dz in (-15.5, 15.5):
        B.rect(-23, ZY + dz - 2.75, 3, 5.5, fc="k", z=8)
        B.rect(-32.5, ZY + dz - 1.5, 9.5, 3, fc=STEEL, z=8)
    B.rect(-13.5, -12, 4, 16, fc=WOOD, z=6); B.rect(-15.5, 4, 8, 2, fc=WOOD, z=6)
    opis(B, -50, 38, -8, 22, "motor NEMA17 42×42×40\nleži 2 mm iznad ploče")
    opis(B, -25.5, 44, 6, 20, "nosač (štampa PETG, 5 mm)\nrupe 4× Ø3,4 na 31×31, otvor Ø23")
    opis(B, -21, ZY + 15.5, 30, 22, "4× M3×10 + podloška\n(u motor ulazi najviše 4,5 mm)")
    opis(B, -18, ZY + 9.5, 36, 9, "2 uvrtna vijka M3 – jedan na ravan deo osovine")
    opis(B, -10, ZY, 30, -2, "remenica GT2 20z, otvor 5 – zupci ka profilu")
    opis(B, -10, ZY - 6.4, 30, -10, "kaiš GT2 6 mm, osa kaiša 10 mm od profila")
    opis(B, -11.5, -6, 30, -8, "2–3 šrafa za drvo 4×16 kroz stopu nosača")
    opis(B, -6, 2, -40, -24, "stopa nosača naleže na bočnu\nstranu profila (poravnanje)")
    B.dim_v(0, ZY, -76, -4, f"{ZY}", fs=5.5)
    B.dim_h(-28, 0, 46, 5, "28", fs=5.5)
    B.dim_h(-10, 0, -18, -5, "10", fs=5.5)

    # ---------------- presek C-C zatezač
    Cc = View(ax, 300, 100, 1.3)
    naslov(ax, 232, 196, "PRESEK C–C: viljuška zateznog točkića Y (1,3 : 1)")
    Cc.rect(-52, -18, 76, 18, fc=C["ploca"], z=1)
    profil(Cc, 0, 0)
    Cc.rect(4, 20, 12, 8, fc=C["sina"], z=4)
    Cc.rect(-45, 0, 45, 4, fc=C["print"], z=4)
    Cc.rect(-20, 0, 5, 34, fc=C["print"], z=4); Cc.rect(-5, 0, 5, 34, fc=C["print"], z=4)
    Cc.rect(-14.5, ZY - 9, 9, 18, fc=C["rem"], z=6)
    Cc.rect(-13.2, ZY + 5.7, 6, 1.4, fc="k", z=8); Cc.rect(-13.2, ZY - 7.1, 6, 1.4, fc="k", z=8)
    Cc.rect(-20, ZY - 2.5, 20, 5, fc=STEEL, z=7)
    Cc.rect(-23, ZY - 4.5, 3, 9, fc=NUT, z=8)
    Cc.rect(-4.2, ZY - 4, 4, 8, fc=NUT, z=8)
    Cc.rect(-15, ZY - 4, 0.5, 8, fc=STEEL, z=8); Cc.rect(-5.5, ZY - 4, 0.5, 8, fc=STEEL, z=8)
    for x in (-38, -28):
        Cc.rect(x - 2, -12, 4, 16, fc=WOOD, z=6); Cc.rect(x - 5, 4, 10, 1, fc=STEEL, z=6); Cc.rect(x - 4, 5, 8, 2, fc=WOOD, z=6)
    opis(Cc, -10, ZY + 9, 20, 20, "zatezni točkić GT2 20z\nsa ležajem, otvor 5")
    opis(Cc, -21.5, ZY, -14, 22, "M5×20 kao osovina")
    opis(Cc, -2.2, ZY, 28, 2, "matica M5 u šestougaonom\ndžepu unutrašnjeg zida")
    opis(Cc, -15, ZY + 3, -18, 36, "podloške 5,3 sa obe strane")
    opis(Cc, -33, 6, -8, 16, "2 šrafa 4×16 + podloška\nu prorezima 4,5×12 (duž Y)\n= zatezanje kaiša")
    opis(Cc, -12, 2, 30, -20, "viljuška (štampa): zidovi 5 mm,\nrazmak 10 mm, stopa 4 mm")
    Cc.dim_h(-10, 0, -18, -5, "10", fs=5.5)

    # ---------------- stezaljka kaiša
    K = View(ax, 30, 18, 2.0)
    naslov(ax, 16, 58, "STEZALJKA KAIŠA (sa strane, 2 : 1) – ista ideja na mostu (Y) i na kolicima (X)")
    K.rect(20, 0, 44, 14, fc="#e08a3c", z=2)
    for x0, sgn in ((20, 1), (64, -1)):
        K.line([(x0 - sgn * 22, 6.3), (x0 + sgn * 16, 6.3), (x0 + sgn * 17.5, 7), (x0 + sgn * 16, 7.7), (x0 + sgn * 3, 7.7)],
               c="k", lw=2.0, z=5)
    K.circ(30, 3, 1.6, fc="white", z=6); K.circ(54, 3, 1.6, fc="white", z=6)
    opis(K, 37.5, 7, 4, 16, "kraj kaiša presavijen „zub u zub“ i uguran u prorez 2,8 × 7 mm, dubine 16 mm")
    opis(K, 54, 3, 30, 4, "2× M3×12 odozgo kroz krajnju ploču\n(drži stezaljku i zatvara proreze)")
    opis(K, 2, 6.3, 6, -9, "kaiš ka zatezaču")
    opis(K, 84, 6.3, 6, -9, "kaiš ka motoru")
    ax.text(232, 62, "Redosled: 1) remenicu navuci na osovinu, ne stezati.  2) motor na nosač (4× M3×10), nosač šrafi u ploču\n"
            "tako da stopa naleže na profil.  3) viljušku zatezača šrafi u sredini proreza.  4) kaiš: jedan kraj u stezaljku,\n"
            "oko remenice i točkića, drugi kraj zategni rukom i uguraj.  5) poravnaj remenicu sa točkićem (kaiš ne sme da\n"
            "penje na obod), stegni uvrtne vijke.  6) dotegni viljuškom: kaiš na sredini raspona treba da popusti ~5 mm\n"
            "pod prstom.  7) M-Y2 u ogledalu; most gurni do zadnjih graničnika na OBE strane pre uključenja (upravnost).",
            fontsize=5.4, va="top", linespacing=1.5)
    snimi(fig, "list5_pogon_y")


# ================================================================ LIST 6
def list6():
    fig, ax = list_(420, 297, "LIST 6 – Pogon ose X: motor, zatezač, šina X, kolica", "6 / 6")
    s = 1.3
    # ---------------- toranj X motora (desni kraj mosta), pogled spreda
    M = View(ax, 30 - 392 * s, 78, s)
    naslov(ax, 16, 280, "DESNI KRAJ MOSTA: nosač motora X (pogled spreda, 1,3 : 1)")
    profil(M, 440, 0)
    M.rect(444, 20, 12, 8, fc=C["sina"], z=4); M.rect(436.5, 23, 27, 10, fc=C["blok"], z=5)
    M.rect(400, 33, 82, 5, fc=C["print"], z=6)
    M.rect(392, 38, 68, 20, fc=C["prof"], z=4)
    M.rect(392, 42, 38, 12, fc=C["sina"], z=5)
    M.rect(429, 38, 5, 43, fc=C["print"], z=7, alpha=0.45); M.rect(466, 38, 5, 43, fc=C["print"], z=7, alpha=0.45)
    M.rect(434, 38, 32, 43, ec="#b26a00", ls="--", lw=0.5, z=7)
    M.rect(426, 81, 48, 5, fc=C["print"], z=7)
    M.rect(429, 86, 42, 40, fc=C["motor"], z=6)
    M.rect(439, 84, 22, 2, fc="#666", z=8)
    M.rect(447.5, 62, 5, 24, fc=STEEL, z=8)
    M.rect(442, 63.5, 16, 1, fc=C["rem"], z=9); M.rect(442, 71.5, 16, 1, fc=C["rem"], z=9)
    M.rect(443.9, 64.5, 12.2, 7, fc="#d0d0d0", z=9, hatch="----", lw=0.3)
    M.rect(442, 72.5, 16, 7, fc=C["rem"], z=9)
    M.rect(392, 65, 52, 6, fc="k", z=8)
    for x in (434.5, 465.5):
        M.rect(x - 2.75, 78, 5.5, 3, fc="k", z=10); M.rect(x - 1.5, 81, 3, 9.5, fc=STEEL, z=10)
    for x in (431.5, 468.5):
        M.poly([(x - 3, 33), (x + 3, 33), (x + 1.5, 34.7), (x - 1.5, 34.7)], fc="k", z=10)
        M.rect(x - 1.5, 34.7, 3, 10.3, fc=STEEL, z=10)
    for x in (410, 430):
        M.rect(x - 5, 39.8, 10, 4, fc=NUT, z=7); M.rect(x - 2.5, 33, 5, 10, fc=STEEL, z=7)
        M.rect(x - 4.75, 30.25, 9.5, 2.75, fc=NUT, z=7)
    opis(M, 460, 110, 14, 10, "motor M-X, osovina nadole")
    opis(M, 474, 83.5, 8, 4, "gornja ploča nosača 5 mm,\notvor Ø23, rupe 31×31")
    opis(M, 465.5, 79.5, 16, -8, "4× M3×10 odozdo u motor")
    opis(M, 458, 76, 24, -16, "remenica GT2 20z –\nzupci dole, glavčina gore")
    opis(M, 468.5, 60, 14, -10, "zidovi nosača (2×, 5 mm)\nispred i iza mosta")
    opis(M, 468.5, 34, 14, -14, "4× M3×12 upuštena odozdo\nu umetke M3 u zidovima")
    opis(M, 400, 68, -2, 22, "kaiš X, osa na Z = 68")
    opis(M, 400, 48, -2, -34, "šina X (kraj na x = 430)")
    opis(M, 420, 31.5, -8, -18, "2× M5×10 + T-matica:\nmost na krajnju ploču")
    opis(M, 450, 62, -34, 44, "kraj osovine 4 mm iznad mosta")
    M.dim_v(58, 81, 482, 6, "23", fs=5.5); M.dim_v(0, 58, 482, 13, "58", fs=5.5)

    # ---------------- zatezač X (levi kraj)
    L = View(ax, 215, 78, s)
    naslov(ax, 180, 280, "LEVI KRAJ MOSTA: zatezni točkić X (1,3 : 1)")
    profil(L, 0, 0)
    L.rect(4, 20, 12, 8, fc=C["sina"], z=4); L.rect(-3.5, 23, 27, 10, fc=C["blok"], z=5)
    L.rect(-22, 33, 82, 5, fc=C["print"], z=6)
    L.rect(0, 38, 66, 20, fc=C["prof"], z=4)
    L.line([(0, 52), (66, 52)], lw=0.3); L.line([(0, 56.2), (66, 56.2)], lw=0.3)
    L.rect(30, 42, 36, 12, fc=C["sina"], z=5)
    L.rect(5, 52, 10, 4, fc=NUT, z=7)
    L.rect(7.5, 53, 5, 20.5, fc=STEEL, z=8)
    L.rect(6, 58, 8, 4, fc=NUT, z=9); L.rect(5, 62, 10, 1, fc=STEEL, z=9)
    L.rect(1, 63.5, 18, 9, fc=C["rem"], z=9)
    L.rect(5.25, 73.5, 9.5, 2.75, fc=NUT, z=9)
    L.rect(16, 65, 50, 6, fc="k", z=8)
    L.line([(-6, 68), (-16, 68)], c="#c62828", lw=1.2)
    L.ax.annotate("", xy=L.p(-18, 68), xytext=L.p(-4, 68), arrowprops=dict(arrowstyle="-|>", color="#c62828", lw=1.2), zorder=20)
    opis(L, 10, 75, 14, 26, "M5×20 (poluokrugla glava) kao osovina")
    opis(L, 10, 68, 40, 20, "zatezni točkić GT2 20z, otvor 5")
    opis(L, 13, 60, 78, -4, "matica M5 + podloška: steže ivice žleba\nizmeđu sebe i T-matice")
    opis(L, 10, 54, 34, -36, "T-matica M5 u gornjem žlebu mosta")
    opis(L, -17, 68, 0, 16, "zatezanje: olabavi,\npovuci ulevo, stegni")
    opis(L, 40, 48, 14, -40, "šina X počinje na x = 30")

    # ---------------- presek D-D: šina X i kolica
    D = View(ax, 385, 95, 1.5)
    naslov(ax, 318, 280, "PRESEK D–D: šina X i kolica (1,5 : 1)")
    profil(D, -38, 38)
    D.rect(-22, 44, 4, 8, fc=NUT, z=6)
    D.rect(-18, 42, 8, 12, fc=C["sina"], z=6)
    D.rect(-13.5, 45.25, 3, 5.5, fc="k", z=7); D.rect(-21.5, 46.5, 8, 3, fc=STEEL, z=7)
    D.rect(-15, 34.5, 10, 27, fc=C["blok"], z=5)
    D.rect(-5, 30, 5, 50, fc=C["print"], z=6)
    for zc in (38, 58):
        D.poly([(0, zc - 3), (0, zc + 3), (-1.7, zc + 1.5), (-1.7, zc - 1.5)], fc="k", z=8)
        D.rect(-8, zc - 1.5, 6.3, 3, fc=STEEL, z=8)
    D.rect(-31, 61, 26, 13, fc=C["print"], z=4)
    D.rect(-22.1, 65, 1.4, 6, fc="k", z=7); D.rect(-34.9, 65, 1.4, 6, fc="k", z=7)
    opis(D, -34, 42, -10, -14, "most 20×20")
    opis(D, -17, 47, -14, -44, "M3×8 + T-matica M3\nu prednji žleb mosta")
    opis(D, -1, 58, 4, 22, "4× M3×8 upuštena\nkroz ploču kolica")
    opis(D, -26, 72, -2, 14, "ruka sa stezaljkom\n(prednja grana kaiša)")
    opis(D, -34.2, 68, -4, -6, "povratna\ngrana")
    opis(D, -8, 36, 10, -16, "klizač MGN12H")
    ax.text(16, 46, "Redosled: 1) šinu X pričvrsti na prednje lice mosta (9 vijaka M3×8: krajnji + svaki drugi), centriraj po visini (po 4 mm).  "
            "2) na krajnje ploče prvo zašrafi nosač motora X (4× M3×12 odozdo),\nzatim ploče na klizače Y (4× M3×8), pa most na ploče "
            "(2× M5×10 sa svake strane) – pre stezanja proveri ugaonikom da je most pod 90° na šine Y.  3) ploča kolica na klizač X\n"
            "(4× M3×8 upuštena, pre montaže nosača olovke).  4) remenica na osovinu M-X, motor na nosač; točkić na levom kraju.  "
            "5) kaiš X kroz stezaljku kolica, zategni pomeranjem točkića;\nremenicu pomeraj po osovini dok kaiš ne ide vodoravno (osa na Z = 68), "
            "pa stegni uvrtne vijke.  Dužina kaiša X: 2 × 440 + 40 + 2 × 25 ≈ 970 mm → seci 1000 mm.",
            fontsize=5.4, va="top", linespacing=1.5)
    snimi(fig, "list6_pogon_x")


def sve():
    list4()
    list5()
    list6()
