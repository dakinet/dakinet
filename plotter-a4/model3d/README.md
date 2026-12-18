# Ploter A4 – 3D model

Parametarski model celog sklopa (55 delova), generisan skriptom `model.py` (CadQuery) po istim merama kao crteži.
**Koncept v0.1: ništa nije sagrađeno, štampani delovi nisu probno odštampani.**

| Fajl | Šta je |
|---|---|
| `model.py` | izvor istine za 3D (`pip install cadquery`, `python3 model.py`) |
| `ploter_a4.step` | ceo sklop u bojama – otvara se u FreeCAD-u, Fusion-u, SolidWorks-u |
| `stl/*.stl` | 11 štampanih delova, u položaju iz sklopa (za štampu okrenuti na ravnu stranu) |
| `viewer/` | pregledač u browseru: okretanje, preseci po X/Y/Z, slojevi (`python3 -m http.server` u tom folderu) |
| `slike/*.png` | gotovi preseci: most i šine Y, olovka i elektromagnet, motor Y, zatezač Y, motor X, vodoravno |

Pojednostavljeno u modelu: zupci remenica i kaiša su glatki, kaiševi su zatvorene petlje (krajevi u stezaljkama nisu
modelovani), T-matice su kvadri, klizači MGN12H nemaju kuglice, elektromagnet je okvir + kalem + klip.
Krajnji prekidači su ucrtani okvirno (nosači nisu razrađeni). Matica u džepu viljuške i umetci M3 nisu modelovani.

Pre štampe: izmeriti kupljene remenice, točkiće, osovine motora i žleb profila, pa po potrebi ispraviti mere u `model.py`.
