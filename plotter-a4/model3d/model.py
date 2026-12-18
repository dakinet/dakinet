#!/usr/bin/env python3
"""3D model A4 plotera (CadQuery). Mere i koordinatni sistem isti kao u crtezi/crtaj.py:
X udesno, Y unazad, Z nagore; (0,0,0) = prednji levi ugao rama na gornjoj površini ploče.

  python3 model.py            -> ploter_a4.step, stl/*.stl (štampani delovi), viewer/model.json

Treba: pip install cadquery. Model je koncept v0.1 – štampani delovi nisu probno odštampani."""
import base64
import json
import os
import struct

import cadquery as cq

OUT = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ mere (iste kao u crtaj.py)
RAM_X, RAM_Y = 460, 400
GY = 215          # prikazani položaj mosta
CX = 230          # prikazani položaj kolica
ZY = 23           # visina ose Y remenica
YM_Y, YI_Y = 379, 15
A4 = (81.5, 40, 297, 210)
PF = GY - 28      # prednje lice ploče kolica (y)

BOJE = dict(ploca="#d9c9a8", ram="#c9ced6", sine="#7f9fc4", klizaci="#3f6fa8", motori="#3d3d3d",
            remenice="#b5b5b5", kaisevi="#151515", stampa="#f2a65a", olovka="#c62828",
            magnet="#8e6bbf", vijci="#30383d", papir="#ffffff", prekidaci="#2e7d32", osovine="#9aa0a6")
GRUPE = dict(ploca="Osnovna ploča", ram="Ram i most (Al profili)", sine="Šine MGN12", klizaci="Klizači MGN12H",
             motori="Motori NEMA17", remenice="Remenice i zatezači", kaisevi="Kaiševi GT2",
             stampa="Štampani delovi", olovka="Olovka", magnet="Elektromagnet", vijci="Vijci i T-matice",
             papir="Papir A4", prekidaci="Krajnji prekidači", osovine="Vođice Ø6 i ležaji")

DELOVI = []       # (naziv, grupa, cq.Workplane, stampa?)


def dodaj(naziv, grupa, w, stl=None):
    DELOVI.append((naziv, grupa, w, stl))
    return w


def box(x, y, z, dx, dy, dz):
    return cq.Workplane("XY").box(dx, dy, dz, centered=False).translate((x, y, z))


def cyl(osa, x, y, z, r, L):
    """Cilindar poluprečnika r, dužine L, od tačke (x,y,z) u smeru +ose ('x','y','z')."""
    w = cq.Workplane("XY").circle(r).extrude(L)
    if osa == "x":
        w = w.rotate((0, 0, 0), (0, 1, 0), 90)
    elif osa == "y":
        w = w.rotate((0, 0, 0), (1, 0, 0), -90)
    return w.translate((x, y, z))


def ogledalo(w):
    return w.mirror("YZ", (RAM_X / 2, 0, 0))


# ------------------------------------------------------------------ standardni delovi
def profil(L):
    """Al profil 20x20, žleb 6 mm, duž +Z, presek u x,y = 0..20."""
    p = box(0, 0, 0, 20, 20, L).edges("|Z").fillet(1.0)
    rez = None
    for (a, b, w, h) in ((7, 0, 6, 1.8), (4.5, 1.8, 11, 4.2), (7, 18.2, 6, 1.8), (4.5, 14, 11, 4.2),
                         (0, 7, 1.8, 6), (1.8, 4.5, 4.2, 11), (18.2, 7, 1.8, 6), (14, 4.5, 4.2, 11)):
        c = box(a, b, 0, w, h, L)
        rez = c if rez is None else rez.union(c)
    return p.cut(rez).cut(cyl("z", 10, 10, 0, 2.1, L))


def profil_y(L, x, y, z):
    return profil(L).rotate((0, 0, 0), (1, 0, 0), -90).translate((x, y, z + 20))


def profil_x(L, x, y, z):
    return profil(L).rotate((0, 0, 0), (0, 1, 0), 90).translate((x, y, z + 20))


def rupe_sine(L):
    return [12.5 + 25 * k for k in range(int((L - 25) / 25) + 1)]


def korisceni(n):
    return sorted(set(list(range(0, n, 2)) + [n - 1]))


def sina(L):
    """MGN12 duž +X, osnova z=0, vrh z=8, y = -6..6."""
    s = box(0, -6, 0, L, 12, 8).edges("|X").chamfer(0.4)
    rez = None
    for x in rupe_sine(L):
        c = cyl("z", x, 0, 0, 1.75, 8).union(cyl("z", x, 0, 3.5, 3.0, 4.5))
        rez = c if rez is None else rez.union(c)
    return s.cut(rez).cut(box(0, -6.2, 4.2, L, 0.9, 1.6)).cut(box(0, 5.3, 4.2, L, 0.9, 1.6))


def klizac():
    """MGN12H: 45,4 x 27, vrh na z=13 od osnove šine; centar u (0,0)."""
    k = box(-22.7, -13.5, 3, 45.4, 27, 10).edges("|Z").chamfer(1.0)
    k = k.cut(box(-22.7, -6.3, 3, 45.4, 12.6, 5.6))
    for dx in (-10, 10):
        for dy in (-10, 10):
            k = k.cut(cyl("z", dx, dy, 9.5, 1.25, 3.5))
    return k


def na_y(w, x, y, z):          # deo modelovan duž +X, vrh +Z  ->  duž +Y
    return w.rotate((0, 0, 0), (0, 0, 1), 90).translate((x, y, z))


def na_prednje_lice(w, x, y, z):   # vrh dela gleda u -Y
    return w.rotate((0, 0, 0), (1, 0, 0), 90).translate((x, y, z))


def motor():
    """NEMA17: prirubnica na z=0, telo z=-40..0, osovina +Z."""
    m = box(-21.15, -21.15, -40, 42.3, 42.3, 40).edges("|Z").chamfer(4)
    m = m.union(cyl("z", 0, 0, 0, 11, 2))
    for dx in (-15.5, 15.5):
        for dy in (-15.5, 15.5):
            m = m.cut(cyl("z", dx, dy, -4.5, 1.25, 4.5))
    return m, cyl("z", 0, 0, 0, 2.5, 24)


def remenica():
    """GT2 20z, otvor 5: glavčina z=0..7,5; obod; zupci z=8,5..15; obod do 16."""
    r = cyl("z", 0, 0, 0, 8, 8.5).union(cyl("z", 0, 0, 8.5, 6.1, 6.5)).union(cyl("z", 0, 0, 15, 8, 1))
    r = r.cut(cyl("z", 0, 0, 0, 2.5, 16)).cut(cyl("x", 0, 0, 3.75, 1.25, 8))
    return r


def tockic():
    """Zatezni točkić GT2 20z sa ležajem: širina 9, obodi Ø18."""
    t = cyl("z", 0, 0, 0, 9, 1).union(cyl("z", 0, 0, 1, 6.1, 7)).union(cyl("z", 0, 0, 8, 9, 1))
    return t.cut(cyl("z", 0, 0, 0, 2.5, 9))


def kais(d):
    """Zatvorena petlja kaiša u XY ravni oko centara (0,0) i (d,0), širina 6 duž +Z."""
    return (cq.Workplane("XY").center(d / 2, 0).slot2D(d + 15.0, 15.0).extrude(6)
            .cut(cq.Workplane("XY").center(d / 2, 0).slot2D(d + 12.2, 12.2).extrude(6)))


def usmeri(w, osa):                 # deo modelovan duž +Z -> duž ±X / -Z
    if osa == "+x":
        return w.rotate((0, 0, 0), (0, 1, 0), 90)
    if osa == "-x":
        return w.rotate((0, 0, 0), (0, 1, 0), -90)
    if osa == "-z":
        return w.rotate((0, 0, 0), (1, 0, 0), 180)
    return w


def vijak(osa, x, y, z, d, L, glava_d, glava_h):
    """Vijak: naleganje glave u (x,y,z), telo ide u smeru +ose, glava u suprotnom."""
    s = cq.Workplane("XY").circle(d / 2).extrude(L).union(
        cq.Workplane("XY").workplane(offset=-glava_h).circle(glava_d / 2).extrude(glava_h))
    if osa == "+x":
        s = s.rotate((0, 0, 0), (0, 1, 0), 90)
    elif osa == "-x":
        s = s.rotate((0, 0, 0), (0, 1, 0), -90)
    elif osa == "+y":
        s = s.rotate((0, 0, 0), (1, 0, 0), -90)
    elif osa == "-z":
        s = s.rotate((0, 0, 0), (1, 0, 0), 180)
    return s.translate((x, y, z))


def spoji(lista):
    r = lista[0]
    for w in lista[1:]:
        r = r.union(w)
    return r


# ================================================================== SKLOP
def napravi():
    vij = []      # svi vijci i T-matice idu u jednu grupu

    # ---------------- osnovna ploča sa rupama
    m5 = [(10, 40), (10, 200), (10, 360), (450, 40), (450, 200), (450, 360), (120, 10), (340, 10), (120, 390), (340, 390)]
    pl = box(-70, 0, -18, 600, 400, 18)
    for (x, y) in m5:
        pl = pl.cut(cyl("z", x, y, -18, 2.75, 18)).cut(cyl("z", x, y, -18, 6, 4))
        vij.append(vijak("+z", x, y, -15, 5, 20, 9.5, 2.75))
        vij.append(box(x - 5, y - 5, 1.8, 10, 10, 4).cut(cyl("z", x, y, 1.8, 2.5, 4)))
    dodaj("Osnovna ploča 600×400×18", "ploca", pl)
    dodaj("Papir A4", "papir", box(A4[0], A4[1], 0, A4[2], A4[3], 0.2))

    # ---------------- ram
    dodaj("Bočni profil L=400 (levi)", "ram", profil_y(400, 0, 0, 0))
    dodaj("Bočni profil L=400 (desni)", "ram", profil_y(400, 440, 0, 0))
    dodaj("Poprečni profil L=420 (prednji)", "ram", profil_x(420, 20, 0, 0))
    dodaj("Poprečni profil L=420 (zadnji)", "ram", profil_x(420, 20, 380, 0))
    for i, (x, y, sx, sy) in enumerate(((20, 20, 1, 1), (440, 20, -1, 1), (20, 380, 1, -1), (440, 380, -1, -1))):
        u = (cq.Workplane("XY").polyline([(0, 0), (20 * sx, 0), (20 * sx, 3 * sy), (3 * sx, 20 * sy), (0, 20 * sy)]).close()
             .extrude(17).translate((x, y, 1.5)))
        dodaj(f"Ugaonik 20×20 ({i + 1})", "ram", u)
        vij.append(vijak("-x" if sx > 0 else "+x", x + 3 * sx, y + 11 * sy, 10, 5, 8, 9.5, 2.75)
                   .mirror("YZ", (x + 3 * sx, 0, 0)))
        vij.append(vijak("+y", x + 11 * sx, y + 3 * sy, 10, 5, 8, 9.5, 2.75).mirror("XZ", (0, y + 3 * sy, 0)))

    # ---------------- šine Y + klizači
    for strana, xc in (("leva", 10), ("desna", 450)):
        dodaj(f"Šina MGN12 300 mm – osa Y ({strana})", "sine", na_y(sina(300), xc, 60, 20))
        dodaj(f"Klizač MGN12H – osa Y ({strana})", "klizaci", na_y(klizac(), xc, GY, 20))
        rp = rupe_sine(300)
        for k in korisceni(len(rp)):
            y = 60 + rp[k]
            vij.append(vijak("-z", xc, y, 23.5, 3, 8, 5.5, 3))
            vij.append(box(xc - 5, y - 5, 14, 10, 10, 4).cut(cyl("z", xc, y, 14, 1.5, 4)))

    # ---------------- most + šina X + klizač X
    dodaj("Most – profil L=460", "ram", profil_x(460, 0, GY - 10, 38))
    dodaj("Šina MGN12 400 mm – osa X", "sine", na_prednje_lice(sina(400), 30, GY - 10, 48))
    dodaj("Klizač MGN12H – osa X", "klizaci", na_prednje_lice(klizac(), CX, GY - 10, 48))
    rp = rupe_sine(400)
    for k in korisceni(len(rp)):
        x = 30 + rp[k]
        vij.append(vijak("+y", x, GY - 13.5, 48, 3, 8, 5.5, 3))
        vij.append(box(x - 5, GY - 8.2, 43, 10, 4, 10).cut(cyl("y", x, GY - 8.2, 48, 1.5, 4)))

    # ---------------- krajnje ploče mosta (L-oblik) sa rebrima i stezaljkom Y kaiša
    kp = box(-22, GY - 30, 33, 60, 60, 5).union(box(38, GY - 10, 33, 22, 40, 5))
    kp = kp.union(box(-22, GY + 10.2, 38, 82, 3, 3)).union(box(-22, GY - 13.2, 38, 50, 3, 3))
    kp = kp.union(box(-16, GY - 20, 26, 12, 40, 7))
    kp = kp.cut(box(-13.5, GY - 20, 28.0, 7, 16, 2.8)).cut(box(-13.5, GY + 4, 28.0, 7, 16, 2.8))
    for dx in (0, 20):
        for dy in (-10, 10):
            kp = kp.cut(cyl("z", dx, GY + dy, 33, 1.7, 5)).cut(cyl("z", dx, GY + dy, 36.3, 3.1, 1.7))
            for zr in (False, True):
                v = vijak("-z", dx, GY + dy, 36.3, 3, 6.3, 6, 1.7)
                vij.append(ogledalo(v) if zr else v)
    for x in (30, 50):
        kp = kp.cut(cyl("z", x, GY, 33, 2.75, 5))
        for zr in (False, True):
            v = vijak("+z", x, GY, 33, 5, 10, 9.5, 2.75)
            t = box(x - 5, GY - 5, 39.8, 10, 10, 4).cut(cyl("z", x, GY, 39.8, 2.5, 4))
            vij.extend([ogledalo(v), ogledalo(t)] if zr else [v, t])
    kpd = ogledalo(kp)
    for dx in (-15.5, 15.5):                      # rupe za nosač X motora u desnoj ploči
        for dy in (-23.5, 23.5):
            kpd = kpd.cut(cyl("z", 450 + dx + (3.5 if dx > 0 else -3.5), GY + dy, 33, 1.7, 5))
    dodaj("Krajnja ploča mosta – leva (sa stezaljkom kaiša)", "stampa", kp, "krajnja_ploca_leva")
    dodaj("Krajnja ploča mosta – desna (sa stezaljkom kaiša)", "stampa", kpd, "krajnja_ploca_desna")

    # ---------------- pogon Y: motor, nosač, remenica, viljuška, točkić, kaiš
    mt, osv = motor()
    nos = box(-28, 352, 0, 5, 48, 46).union(box(-23, 352, 0, 23, 48, 4)).union(box(-23, 396, 4, 23, 4, 34))
    nos = nos.cut(cyl("x", -28, YM_Y, ZY, 11.5, 5))
    for dy in (-15.5, 15.5):
        for dz in (-15.5, 15.5):
            nos = nos.cut(cyl("x", -28, YM_Y + dy, ZY + dz, 1.7, 5))
    for y in (358, 390):
        nos = nos.cut(cyl("z", -11.5, y, 0, 2.2, 4))
    vilj = box(-45, 2, 0, 45, 26, 4).union(box(-20, 2, 0, 5, 26, 34)).union(box(-5, 2, 0, 5, 26, 34))
    vilj = vilj.cut(cyl("x", -20, YI_Y, ZY, 2.6, 20))
    for x in (-38, -28):
        vilj = vilj.cut(box(x - 2.25, 9, 0, 4.5, 12, 4))
    for strana, zr in (("levi", False), ("desni", True)):
        f = ogledalo if zr else (lambda w: w)
        dodaj(f"Motor Y ({strana})", "motori", f(usmeri(mt, "+x").translate((-28, YM_Y, ZY))))
        dodaj(f"Osovina motora Y ({strana})", "osovine", f(usmeri(osv, "+x").translate((-28, YM_Y, ZY))))
        dodaj(f"Nosač motora Y ({strana})", "stampa", f(nos), "nosac_motora_y_" + strana)
        dodaj(f"Remenica GT2 20z – Y ({strana})", "remenice", f(usmeri(remenica(), "+x").translate((-22, YM_Y, ZY))))
        dodaj(f"Viljuška zatezača Y ({strana})", "stampa", f(vilj), "viljuska_zatezaca_y_" + strana)
        dodaj(f"Zatezni točkić GT2 – Y ({strana})", "remenice", f(usmeri(tockic(), "+x").translate((-14.5, YI_Y, ZY))))
        k = kais(YM_Y - YI_Y).rotate((0, 0, 0), (1, 0, 0), 90).rotate((0, 0, 0), (0, 0, 1), 90)
        dodaj(f"Kaiš GT2 – Y ({strana})", "kaisevi", f(k.translate((-13, YI_Y, ZY))))
        vij.append(f(vijak("+x", -20, YI_Y, ZY, 5, 20, 9, 3)))
        for dy in (-15.5, 15.5):
            for dz in (-15.5, 15.5):
                vij.append(f(vijak("-x", -23, YM_Y + dy, ZY + dz, 3, 9.5, 5.5, 3)))

    # ---------------- pogon X: nosač motora (kapija), motor, remenica, točkić, kaiš
    kap = box(426, GY - 26, 81, 48, 52, 5).union(box(429, GY - 26, 38, 42, 5, 43)).union(box(429, GY + 21, 38, 42, 5, 43))
    kap = kap.cut(cyl("z", 450, GY, 81, 11.5, 5))
    for dx in (-15.5, 15.5):
        for dy in (-15.5, 15.5):
            kap = kap.cut(cyl("z", 450 + dx, GY + dy, 81, 1.7, 5))
            vij.append(vijak("+z", 450 + dx, GY + dy, 81, 3, 9.5, 5.5, 3))
        for dy in (-23.5, 23.5):
            x = 450 + dx + (3.5 if dx > 0 else -3.5)
            kap = kap.cut(cyl("z", x, GY + dy, 38, 2.0, 8))
            vij.append(vijak("+z", x, GY + dy, 34.7, 3, 10.3, 6, 1.7))
    dodaj("Nosač motora X (kapija)", "stampa", kap, "nosac_motora_x")
    dodaj("Motor X", "motori", usmeri(mt, "-z").translate((450, GY, 86)))
    dodaj("Osovina motora X", "osovine", usmeri(osv, "-z").translate((450, GY, 86)))
    dodaj("Remenica GT2 20z – X", "remenice", usmeri(remenica(), "-z").translate((450, GY, 79.5)))
    dodaj("Zatezni točkić GT2 – X", "remenice", tockic().translate((10, GY, 63.5)))
    dodaj("Kaiš GT2 – X", "kaisevi", kais(440).translate((10, GY, 65)))
    vij.append(vijak("-z", 10, GY, 73.5, 5, 20.5, 9.5, 2.75))
    vij.append(cq.Workplane("XY").polygon(6, 9.2).extrude(4).translate((10, GY, 58)).cut(cyl("z", 10, GY, 58, 2.5, 4)))
    vij.append(box(5, GY - 5, 52, 10, 10, 4).cut(cyl("z", 10, GY, 52, 2.5, 4)))

    # ---------------- kolica i nosač olovke
    kol = box(CX - 30, PF, 20, 60, 5, 108).union(box(CX - 15, GY - 23, 61, 30, 26, 13))
    kol = kol.cut(box(CX - 15, GY - 7.9, 64.5, 30, 2.9, 9.5))
    for dx in (-10, 10):
        for dz in (-10, 10):
            kol = kol.cut(cyl("y", CX + dx, PF, 48 + dz, 1.7, 5)).cut(cyl("y", CX + dx, PF, 48 + dz, 3.1, 1.7))
            vij.append(vijak("+y", CX + dx, PF + 1.7, 48 + dz, 3, 6.3, 6, 1.7))
    dodaj("Ploča kolica sa rukom za kaiš X", "stampa", kol, "ploca_kolica")
    yr = PF - 12                               # osa šipki Ø6
    for ime, z0, stl in (("Donji držač šipki", 22, "drzac_sipki_donji"), ("Gornji držač šipki", 84, "drzac_sipki_gornji")):
        d = box(CX - 25, PF - 22, z0, 50, 22, 10)
        for dx in (-15, 15):
            d = d.cut(cyl("z", CX + dx, yr, z0, 3.05, 10))
        if z0 > 50:
            d = d.cut(cyl("z", CX, PF - 11, z0, 4, 10))
        dodaj(ime, "stampa", d, stl)
    for dx in (-15, 15):
        dodaj("Vođica Ø6 × 72", "osovine", cyl("z", CX + dx, yr, 22, 3, 72))
        dodaj("Linearni ležaj LM6UU", "osovine", cyl("z", CX + dx, yr, 43.5, 6, 19).cut(cyl("z", CX + dx, yr, 43.5, 3.05, 19)))
    kl = box(CX - 25, PF - 22, 38, 50, 20, 30).union(box(CX - 9, PF - 38, 38, 18, 16, 30))
    kl = kl.union(box(CX - 5, PF - 21, 68, 10, 4, 7)).union(box(CX - 5, PF - 21, 72, 10, 12, 3))
    for dx in (-15, 15):
        kl = kl.cut(cyl("z", CX + dx, yr, 38, 6.05, 30))
    kl = kl.cut(cyl("z", CX, PF - 30, 38, 5.3, 30)).cut(cyl("z", CX, PF - 11, 72, 1.2, 3))
    kl = kl.cut(cyl("y", CX, PF - 38, 53, 2.1, 6)).cut(box(CX - 1, PF - 38, 38, 2, 5, 30))
    dodaj("Klizač olovke sa stezaljkom", "stampa", kl, "klizac_olovke")
    vij.append(vijak("+y", CX, PF - 38, 53, 4, 6, 12, 4))
    pen = cyl("z", CX, PF - 30, 8, 5, 132).union(
        cq.Workplane("XY").add(cq.Solid.makeCone(0.4, 5, 8)).translate((CX, PF - 30, 0)))
    dodaj("Hemijska / gel olovka", "olovka", pen)
    okv = box(CX - 8, PF - 18, 96, 16, 14, 30).cut(box(CX - 8, PF - 18, 98, 16, 12.5, 26))
    okv = okv.cut(cyl("z", CX, PF - 11, 96, 3.3, 30))
    dodaj("Elektromagnet JF-0530B – okvir", "magnet", okv)
    dodaj("Elektromagnet – kalem", "magnet", cyl("z", CX, PF - 11, 98.5, 6, 25).cut(cyl("z", CX, PF - 11, 98.5, 3.3, 25)))
    dodaj("Elektromagnet – klip Ø6 (isključen, izvučen)", "osovine",
          cyl("z", CX, PF - 11, 80, 3, 53).union(cyl("z", CX, PF - 11, 129, 4.5, 1.5)))
    dodaj("Kuka (žica Ø1,2)", "osovine", cyl("z", CX, PF - 11, 70, 0.6, 10).union(cyl("y", CX, PF - 15, 70, 0.6, 4)))

    # ---------------- krajnji prekidači (položaj okviran)
    dodaj("Krajnji prekidač KP-X", "prekidaci", box(34, GY - 27, 38, 10, 6, 20))
    dodaj("Krajnji prekidač KP-Y", "prekidaci", box(21, 40, 22, 6, 20, 10))

    dodaj("Vijci, matice i T-matice", "vijci", cq.Workplane("XY").add(cq.Compound.makeCompound([v.val() for v in vij])))


def b64(fmt, data):
    return base64.b64encode(struct.pack(f"<{len(data)}{fmt}", *data)).decode()


def izvezi():
    os.makedirs(os.path.join(OUT, "stl"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "viewer"), exist_ok=True)
    asm = cq.Assembly(name="ploter_a4")
    zapisi = []
    for i, (naziv, grupa, w, stl) in enumerate(DELOVI):
        asm.add(w, name=f"d{i:03d}", color=cq.Color(*[int(BOJE[grupa][j:j + 2], 16) / 255 for j in (1, 3, 5)]))
        if stl:
            cq.exporters.export(w, os.path.join(OUT, "stl", stl + ".stl"), tolerance=0.05, angularTolerance=0.2)
        pos, idx = [], []
        for s in w.vals():
            vs, ts = s.tessellate(0.08, 0.25)
            o = len(pos) // 3
            for v in vs:
                pos.extend((round(v.x, 3), round(v.y, 3), round(v.z, 3)))
            for t in ts:
                idx.extend((t[0] + o, t[1] + o, t[2] + o))
        zapisi.append(dict(naziv=naziv, grupa=grupa, boja=BOJE[grupa], pos=b64("f", pos), idx=b64("I", idx)))
    asm.save(os.path.join(OUT, "ploter_a4.step"))
    with open(os.path.join(OUT, "viewer", "model.json"), "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(z, ensure_ascii=False) for z in zapisi) + "\n]\n")
    with open(os.path.join(OUT, "viewer", "grupe.json"), "w", encoding="utf-8") as f:
        json.dump([dict(id=g, naziv=n, boja=BOJE[g]) for g, n in GRUPE.items()], f, ensure_ascii=False, indent=1)
    print(len(DELOVI), "delova")


if __name__ == "__main__":
    napravi()
    izvezi()
