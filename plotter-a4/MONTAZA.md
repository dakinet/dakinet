# Ploter A4 – mehanika i montaža

Crteži: [list 4](crtezi/list4_ram_i_sine.png) (ram, ploča, šine), [list 5](crtezi/list5_pogon_y.png) (pogon Y),
[list 6](crtezi/list6_pogon_x.png) (pogon X), [list 2](crtezi/list2_nosac_olovke.png) (nosač olovke).
**Ništa nije sagrađeno.** Mere standardnih delova (NEMA17, MGN12H, GT2 remenica) su kataloške; mere profila, remenice i
točkića proveriti pomičnim merilom na kupljenim komadima pre štampe nosača.

Koordinate: X udesno, Y unazad, Z nagore; (0,0,0) = prednji levi ugao rama na gornjoj površini ploče.

## 1. Vijci i sitni delovi

| Mesto | Vijak | Kom. | Uz to |
|---|---|---|---|
| Ram na ploču (odozdo) | M5×20 poluokrugla glava (ISO 7380) | 10 | 10 podloški M5, 10 T-matica M5 |
| Uglovi rama | M5×8 | 8 | 4 ugaonika 20×20, 8 T-matica M5 |
| Šine Y na bočne profile | M3×8 imbus (DIN 912) | 14 | 14 T-matica M3 |
| Šina X na most | M3×8 imbus | 9 | 9 T-matica M3 |
| Krajnje ploče na klizače Y | M3×8 upuštena (DIN 7991) | 8 | – |
| Ploča kolica na klizač X | M3×8 upuštena | 4 | – |
| Most na krajnje ploče | M5×10 poluokrugla | 4 | 4 T-matice M5 |
| Motori na nosače | M3×10 imbus | 12 | 12 podloški M3 |
| Nosač X motora na krajnju ploču | M3×12 upuštena | 4 | 4 mesingana umetka M3 (ili matice u džepovima) |
| Stezaljke kaiša Y (2 kom) | M3×12 | 4 | 4 matice M3 |
| Osovine zatezača Y | M5×20 | 2 | 2 matice M5, 4 podloške M5 |
| Osovina zatezača X | M5×20 poluokrugla | 1 | 1 T-matica M5, 1 matica M5, 2 podloške |
| Nosači Y motora i viljuške u ploču | šraf za drvo 4×16 | 10 | 4 podloške (viljuške) |
| Stezanje olovke | M4×25 krilni | 1 | 1 matica M4 |
| Ispod ploče | gumena nožica | 4 | – |

Ukupno T-matica: **M5 – 23 kom** (uzmi 30), **M3 – 23 kom** (uzmi 30). Širina žleba profila određuje tip T-matice.

Dve dužine su kritične:
- **M3×8 u klizač MGN12H** (ploča 5 mm → u klizač ulazi 3 mm). Navoj klizača je dubok ~3,5 mm; duži vijak udara u šinu i koči.
- **M3×10 u motor** (nosač 5 mm + podloška → u motor ulazi ~4,5 mm). Duži vijak može da ošteti namotaj.

## 2. Ram (list 4)

- 2 bočna profila L = 400 idu celom dužinom; 2 poprečna L = 420 stoje čeono između njih → spolja 460 × 400.
- U svakom unutrašnjem uglu ugaonik 20×20 sa 2× M5×8 + T-matica. Stegnuti tek kad su dijagonale jednake (±0,5 mm).
- Ram mora da leži ravno: sastavljati na ravnoj ploči (staklo, radna ploča), ne u ruci.

## 3. Ram na osnovnu ploču (list 4, presek A–A)

- Ploča 600 × 400 × 18; ram je centriran po širini (po 70 mm levo i desno), prednja i zadnja ivica u ravni.
- 10 rupa Ø5,5: bočni profili na x = 10 i 450, y = 40 / 200 / 360; poprečni na y = 10 i 390, x = 120 / 340.
- Sa donje strane svaka rupa upuštena Ø12 × 4 mm, da glava vijka ne viri.
- M5×20 + podloška odozdo u T-maticu u **donjem** žlebu profila (u profil ulazi ~5 mm).
- T-matice ubaciti u donje žlebove pre nego što se ram zatvori ugaonicima, ako nisu tip koji se ubacuje naknadno.

## 4. Šine Y na bočne profile

- Šina MGN12 300 mm leži na gornjoj strani bočnog profila, od y = 60 do y = 360, centrirana (po 4 mm od ivica).
- Rupe u šini su na 25 mm. Vijak M3×8 + T-matica M3 u obe krajnje rupe i u svaku drugu između → 7 po šini.
- Klizač ne skidati sa šine (kuglice ispadaju). Ako se šina isporučuje sa plastičnim umetkom, klizač prebaciti preko njega.
- **Paralelnost:** leva šina se pritegne do kraja i služi kao referenca. Desna se pritegne lako, montira se most,
  provuče 5–6 puta celim hodom, pa se desna šina priteže vijak po vijak dok most stoji kod tog vijka.

## 5. Most

- Krajnja ploča (štampa PETG ili Al 5 mm, L-oblik 82 × 60) ide na klizač Y sa 4× M3×8 upuštena (raster 20 × 20).
- Profil mosta L = 460 leži na obe ploče; sa svake strane 2× M5×10 odozdo u T-matice donjeg žleba (na 30 i 50 mm od kraja).
  Ploča ima plitak kanal širine 20 mm u koji most naleže – to drži ugao.
- Šina X 400 mm na **prednjem** licu mosta, od x = 30 do 430, centrirana po visini; 9× M3×8 + T-matica.
- Pre stezanja M5 proveriti ugaonikom da je most pod 90° na šinu Y.

## 6. Pogon Y (list 5)

- **Motor:** leži vodoravno spolja uz zadnji kraj bočnog profila, osovina ka profilu, osa na Z = 23 mm, y = 379.
  Nosač je štampana ploča 5 mm (otvor Ø23, 4 rupe Ø3,4 na 31 × 31) sa stopom koja naleže na bok profila;
  u ploču ide sa 2–3 šrafa 4×16. Motor na nosač sa 4× M3×10.
- **Remenica** GT2 20 zuba na osovini, zupci ka profilu; osa kaiša je 10 mm od profila. Jedan uvrtni vijak na ravan deo osovine.
- **Zatezni točkić** napred (y = 15) u štampanoj viljušci: M5×20 kao osovina, matica u džepu unutrašnjeg zida.
  Viljuška je u ploču zašrafljena kroz proreze 4,5 × 12 → pomeranjem ±4 mm zateže se kaiš.
- **Kaiš** 850 mm po strani. Gornja grana ide u stezaljku ispod krajnje ploče mosta; donja se slobodno vraća.
  Krajevi se presaviju „zub u zub“ i uguraju u prorez 2,8 × 7 mm.
- Desna strana je ogledalo leve. Pre uključenja most gurnuti do zadnjeg graničnika na obe strane – tako se dobija upravnost.

## 7. Pogon X (list 6)

- **Motor** stoji uspravno iznad desnog kraja mosta, osovina nadole. Nosač je štampana „kapija“: gornja ploča 5 mm
  na dva zida visine 43 mm (ispred i iza mosta), zašrafljena odozdo u desnu krajnju ploču (4× M3×12 upuštena).
  Kraj osovine je 4 mm iznad mosta.
- **Remenica** zupcima nadole; osa kaiša na Z = 68 mm (10 mm iznad mosta).
- **Zatezni točkić** na levom kraju: M5×20 kroz točkić u T-maticu gornjeg žleba mosta, sa maticom koja steže ivice žleba.
  Zatezanje: olabaviti, povući ulevo, stegnuti.
- **Kolica:** ploča 60 × 108 × 5 na klizač X sa 4× M3×8 upuštena (pre montaže nosača olovke, jer ga on pokriva).
  Ruka preko mosta drži prednju granu kaiša u istoj stezaljci kao na osi Y. Kaiš 1000 mm.

## 8. Redosled celog sklopa

1. Ram → ploča → šine Y (§2–4).
2. Krajnje ploče: na desnu prvo nosač X motora; obe na klizače Y.
3. Most sa već montiranom šinom X na ploče; upravnost; paralelnost desne šine Y.
4. Ploča kolica, nosač olovke (list 2).
5. Nosači Y motora, viljuške, remenice, kaiševi Y.
6. Motor X, točkić X, kaiš X.
7. Krajnji prekidači, kablovi, elektronika (list 3).

## 9. Šta treba proveriti na stvarnim delovima

- Širinu žleba i dubinu šupljine profila (crtano za žleb 6 mm, dubina ~6 mm) – od toga zavise T-matice i dužina M5×20.
- Položaj prve rupe na šinama (kod nekih proizvođača 10, kod nekih 12,5 mm od kraja).
- Širinu i prečnik oboda remenice (crtano 16 mm ukupno) i točkića (crtano 9 mm širine, obod Ø18).
- Dužinu osovine motora (crtano 24 mm) – od nje zavisi da li remenica staje između nosača i profila.
- Zazori su mali na tri mesta: motor Y 2 mm iznad ploče, glave M5 ispod krajnje ploče 2 mm od kaiša Y,
  kraj osovine X motora 4 mm iznad mosta.
