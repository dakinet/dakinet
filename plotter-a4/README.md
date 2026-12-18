# Ploter A4 – hemijska olovka + elektromagnet (v0.1, koncept)

Stoni XY ploter za papir A4 (položeno, 297 × 210 mm). Olovku diže **elektromagnet**, spušta je sopstvena težina.
**Stanje: projekat na papiru – ništa nije sagrađeno ni izmereno.** Mere su proverene samo međusobno (crtež se
generiše iz istih brojeva), ne na stvarnim delovima.

| Crtež | Sadržaj |
|---|---|
| [`crtezi/list1_sklop.png`](crtezi/list1_sklop.png) | Sklop: tlocrt, pogled spreda, bočni pogled, pozicije |
| [`crtezi/list2_nosac_olovke.png`](crtezi/list2_nosac_olovke.png) | Nosač olovke sa elektromagnetom: spušteno / podignuto / spreda |
| [`crtezi/list3_elektrika.png`](crtezi/list3_elektrika.png) | Električna blok šema |
| [`crtezi/list4_ram_i_sine.png`](crtezi/list4_ram_i_sine.png) | Ram, plan bušenja ploče, pričvršćivanje šina (presek A–A), ugao rama |
| [`crtezi/list5_pogon_y.png`](crtezi/list5_pogon_y.png) | Pogon Y: nosač motora, remenica, viljuška zatezača, stezaljka kaiša |
| [`crtezi/list6_pogon_x.png`](crtezi/list6_pogon_x.png) | Pogon X: motor na mostu, zatezač, šina X, kolica |

Montaža korak po korak i tabela vijaka: [`MONTAZA.md`](MONTAZA.md).

3D model sa presecima (STEP, STL štampanih delova, pregledač): [`model3d/`](model3d/README.md).

Isti crteži postoje i kao `.svg`. Izvor istine za mere je `crtezi/crtaj.py` + `crtezi/crtaj_detalji.py` (`python3 crtaj.py`, treba `matplotlib`).

## 1. Kako radi

- **Kinematika:** klasičan portal. Most (Al profil 20×20) ide po dve šine MGN12 levo i desno – to je **osa Y**.
  Kolica olovke idu po šini MGN12 na prednjoj strani mosta – to je **osa X**.
- **Pogon:** tri motora NEMA17 i zupčasti kaiš GT2 6 mm. Osa Y ima po jedan motor sa svake strane (most se ne krivi);
  oba rade sa istog signala. Osa X ima motor na desnom kraju mosta.
- **Rezolucija:** remenica 20 zuba × korak 2 mm = 40 mm po obrtaju; 200 koraka × 1/16 = 3200 koraka/obrt →
  **80 koraka/mm = 0,0125 mm po mikrokoraku**. Stvarna tačnost crteža zavisi od zazora olovke u držaču (realno ~0,1–0,2 mm).
- **Olovka:** stegnuta je u klizač koji slobodno klizi vertikalno po dve šipke Ø6 (ležaji LM6UU).
  - Elektromagnet **isključen** → klizač leži na papiru svojom težinom (olovka crta, pritisak je uvek isti i prati neravnine).
  - Elektromagnet **uključen** → klip se uvlači 6 mm: prva 2 mm su prazan hod kuke, sledeća 4 mm podižu olovku.
  - Zašto ovako, a ne obrnuto: mali elektromagneti se greju ako su stalno pod naponom. Ovde je pod strujom samo u
    praznom hodu, i to sa smanjenom strujom držanja (PWM ~40 %).
- **Upravljanje:** Arduino UNO + CNC Shield V3 + firmver GRBL 1.1. Računar šalje G-kod preko USB-a.
  `M3` = olovka gore, `M5` = olovka dole.

## 2. Glavne mere

| Šta | Mera |
|---|---|
| Osnovna ploča | 600 × 400 × 18 mm |
| Ram od profila 20×20 | 460 × 400 mm spolja, otvor 420 × 360 |
| Gabarit preko motora | ≈ 596 × 400 × 140 mm (visina sa olovkom) |
| Šine Y / X | MGN12 300 mm (2 kom) / MGN12 400 mm (1 kom) |
| Mehanički hod Y / X | 254 / 354 mm |
| Radno polje (soft limit) | **310 × 230 mm** – A4 + ~6–10 mm sa svake strane |
| Osa olovke ispred ose mosta | 58 mm |
| Podizanje olovke | 4 mm |

## 3. Spisak delova (BOM)

### Mehanika

| # | Deo | Kol. | Napomena |
|---|---|---|---|
| 1 | Ploča iverica/šperploča 600×400×18 | 1 | stolar / stovarište, sečenje po meri |
| 2 | Al profil 20×20 (T-žleb 6 mm), L = 400 | 2 | bočni |
| 3 | Al profil 20×20, L = 420 | 2 | poprečni |
| 4 | Al profil 20×20, L = 460 | 1 | most |
| 5 | Ugaonik 20×20 za profil + vijci M5 + T-matice M5 | 4 kompleta | uglovi rama |
| 6 | Linearna šina MGN12 300 mm sa klizačem MGN12H | 2 | osa Y |
| 7 | Linearna šina MGN12 400 mm sa klizačem MGN12H | 1 | osa X |
| 8 | T-matice M3 za žleb 6 mm + vijci M3×8 | ~30 | šine se šrafe na svaku 2. rupu (korak rupa 25 mm) |
| 9 | Koračni motor NEMA17, 1,8°, 42×42×40 (npr. 17HS4401) | 3 | struja se ograničava na ~0,8 A |
| 10 | Remenica GT2 20 zuba, otvor 5 mm, za kaiš 6 mm | 3 | |
| 11 | Zatezni točkić GT2 20 zuba sa ležajem (otvor 5 mm) | 3 | |
| 12 | Kaiš GT2 otvoreni, 6 mm | 3 m | Y: 2 × ~0,8 m, X: ~1 m |
| 13 | Šipka brušena Ø6, L = 72 | 2 | vođice klizača olovke |
| 14 | Linearni ležaj LM6UU | 2 | |
| 15 | Vijci, matice, T-matice, šrafovi za drvo | komplet | tačan spisak: `MONTAZA.md` §1 |
| 16 | Štampani delovi (PETG/PLA) | vidi dole | ili Al lim 3–5 mm ručno |
| 17 | Lim 0,5–1 mm ~320×230 + 4 magneta, ili lepljiva traka | 1 | držanje papira |

**Štampani delovi** (prvi STL u `model3d/stl/`, nisu probno odštampani): 2× krajnja ploča mosta sa stezaljkom Y kaiša,
2× nosač Y motora, 2× nosač Y zatezača, nosač X motora, nosač X zatezača, ploča kolica sa rukom za X kaiš,
gornji i donji držač šipki, klizač sa stezaljkom olovke, 2× nosač krajnjeg prekidača.

### Elektronika

| # | Deo | Kol. | Napomena |
|---|---|---|---|
| 20 | Arduino UNO R3 (ili klon) + USB kabl | 1 | |
| 21 | CNC Shield V3 | 1 | |
| 22 | Drajver A4988 sa hladnjakom | 3 | tiša varijanta: TMC2208/TMC2209 (isti raspored pinova) |
| 23 | Elektromagnet push-pull 12 V, tip JF-0530B (hod 10 mm) | 1 | jači: JF-0730B ako se pokaže slab |
| 24 | N-MOSFET logic-level IRLZ44N (ili gotov MOSFET modul) | 1 | |
| 25 | Dioda 1N5819 ili 1N4007 | 1 | obavezno preko elektromagneta |
| 26 | Otpornici 220 Ω i 10 kΩ | 1 + 1 | |
| 27 | Mikroprekidač sa polugom (krajnji prekidač) | 2 | |
| 28 | Napajanje 12 V / 5 A | 1 | |
| 29 | Kablovi 4×0,25 za motore, 2×0,25, konektori, spiralno crevo | – | kabl do kolica mora slobodno da se savija |

### Nabavka u Srbiji

Iz ovog okruženja **nisam mogao da proverim zalihe i cene u domaćim radnjama** (pretraga vraća uglavnom strane sajtove).
Šta je realno:

- Svi delovi osim ploče su **standardni delovi za 3D štampače / CNC**. Traže se pod tim nazivima: „MGN12H 300“,
  „NEMA17 17HS4401“, „GT2 20T remenica“, „GT2 kaiš 6mm“, „CNC shield V3“, „A4988“, „LM6UU“, „aluminijumski profil 2020“.
- Gde tražiti: domaće radnje za 3D štampu i Arduino elektroniku, KupujemProdajem, Kupindo/Limundo. Na Kupindu postoje
  oglasi za CNC Shield V3, A4988 i NEMA17 motore (viđeno u pretrazi, zalihe nisu potvrđene).
- **Najteže se nalazi lokalno:** push-pull elektromagnet JF-0530B (nijedan domaći prodavac nije nađen u pretrazi) –
  verovatno AliExpress ili prodavac iz regiona. Rezerva: elektromagnet centralne brave ili servo SG90 (vidi §8).
- Al profil 20×20: ako ga nema na komad, može se zameniti kvadratnom Al cevi 20×20×2 iz gvožđare (tada se šine
  šrafe kroz bušene rupe sa M3 maticama umesto T-matica).
- Konkretni prodavci, linkovi i cene iz pretrage: [`NABAVKA.md`](NABAVKA.md). Okvirno **280–330 €** po domaćim cenama
  (šine MGN12 su oko polovine); iz Kine oko 100–150 €.

## 4. Elektrika (list 3)

- Napajanje 12 V na klemu CNC shield-a. **Ista masa** za shield i MOSFET stepen.
- Drajveri u ležišta X, Y i A. Ispod svakog sva tri džampera M0/M1/M2 → 1/16 koraka.
- **Kloniranje Y na A:** dva džampera na shield-u u redu označenom „Y“ (blok sa oznakama X/Y/Z/D12 pored drajvera A:
  jedan džamper za STEP, jedan za DIR).
- Motor M-Y2 stoji u ogledalu prema M-Y1 → mora da se vrti u suprotnom smeru: **okrenuti njegov utikač za 180°**.
- Struja drajvera: A4988 sa Rs = 0,1 Ω → Vref = 8 × Rs × I = **0,64 V za 0,8 A**. (Klonovi sa Rs = 0,05 Ω → 0,32 V.
  Pročitati otpornik na pločici: „R100“ = 0,1 Ω, „R050“ = 0,05 Ω.)
- Krajnji prekidači: KP-X na pinove X– i GND, KP-Y na Y– i GND (kontakt C–NO).
- **Elektromagnet:** GRBL 1.1 daje PWM vretena na **D11**, a to je na CNC Shield V3 pin označen **„Z+“** (poznata zamena
  D11/D12 između GRBL 0.9 i 1.1). Sa tog pina preko 220 Ω na gejt IRLZ44N, 10 kΩ sa gejta na masu, elektromagnet između
  +12 V i drejna, dioda paralelno elektromagnetu (katoda na +12 V).
- Elektromagnet JF-0530B prodavci navode kao „300 mA trajno / do ~1 A kratkotrajno“ i ne preporučuju stalno uključenje.
  Zato: pun napon ~0,1 s za podizanje, pa držanje na ~40 %.

## 5. Firmver i podešavanja (GRBL 1.1)

U `config.h` pre kompajliranja (nema ose Z, pa homing samo X i Y):

```c
#define HOMING_CYCLE_0 ((1<<X_AXIS)|(1<<Y_AXIS))
// #define HOMING_CYCLE_1 ...   <- zakomentarisati
```

Početna podešavanja (poslati iz UGS konzole):

| Parametar | Vrednost | Značenje |
|---|---|---|
| `$100`, `$101` | 80 | koraka/mm X, Y |
| `$110`, `$111` | 6000 | maks. brzina mm/min (početi sa 3000) |
| `$120`, `$121` | 800 | ubrzanje mm/s² (početi sa 400) |
| `$130`, `$131` | 310, 230 | hod X, Y |
| `$20` / `$22` | 1 / 1 | soft limit / homing uključen |
| `$23` | po potrebi | smer homing-a (ka prednjem levom uglu) |
| `$3` | po potrebi | obrtanje smera osa |
| `$30` / `$31` | 1000 / 0 | S1000 = 100 % PWM |
| `$32` | 0 | laser mod isključen |
| `$1` | 255 | motori ostaju pod strujom (most ne „beži“) |

Makroi olovke:

```gcode
; olovka GORE
M3 S1000
G4 P0.10
M3 S400
; olovka DOLE
M5
G4 P0.15
```

## 6. Softver (od crteža do papira)

1. Crtež kao vektor (SVG) – Inkscape. Tekst pretvoriti u putanje.
2. SVG → G-kod: `vpype` sa dodatkom `vpype-gcode` (optimizuje redosled linija), ili Inkscape dodatak za G-kod.
   U profil upisati makroe iz §5 umesto Z pokreta. Primer profila za vpype-gcode (**nije isproban**):

   ```toml
   [gwrite.ploter_a4]
   unit = "mm"
   invert_y = true
   document_start = "G21\nG90\nM3 S1000\nG4 P0.1\nM3 S400\n"
   segment_first = "G0 X{x:.2f} Y{y:.2f}\nM5\nG4 P0.15\n"
   segment = "G1 X{x:.2f} Y{y:.2f} F3000\n"
   line_end = "M3 S1000\nG4 P0.1\nM3 S400\n"
   document_end = "G0 X0 Y0\nM5\n"
   ```
3. Slanje: Universal Gcode Sender (UGS) ili LaserGRBL. Redosled: `$H` (homing) → postaviti papir → start.

## 7. Redosled izrade

1. Iseći ploču i profile; sastaviti ram ugaonicima, proveriti dijagonale (razlika < 1 mm), pričvrstiti na ploču.
2. Šine Y: prvu poravnati uz ivicu profila i stegnuti; drugu stegnuti labavo, montirati most, provući ga napred–nazad
   pa tek onda dotegnuti (tako se šine same dovedu u paralelu).
3. Šina X na prednje lice mosta, kolica, nosač olovke.
4. Motori, zatezači, kaiševi (zategnuti da „zvone“ nisko, bez preterivanja).
5. Elektronika na ploči pozadi; **prvo podesiti Vref bez motora**, pa tek onda priključiti motore.
6. Proba osa pojedinačno (`G91 G0 X10`), provera smera, pa homing.
7. Proba elektromagneta bez olovke, pa sa olovkom; izmeriti grejanje posle 5 min držanja.
8. Kalibracija: nacrtati kvadrat 100×100, izmeriti, po potrebi korigovati `$100/$101`; proveriti dijagonale (upravnost).

## 8. Šta nije provereno / rizici

- **Sila elektromagneta na 6 mm hoda** nije izmerena. Deklarisanih 5 N važi blizu uvučenog položaja; na punom hodu je
  višestruko manja – zato je hod ograničen odstojnikom. Ako ne podigne klizač (~40–60 g sa olovkom): smanjiti hod na
  4 mm (zazor 1 + podizanje 3), uzeti jači elektromagnet, ili olakšati klizač.
- **Pritisak hemijske olovke:** obična (uljana) hemijska traži veći pritisak (~1 N i više) od gel olovke ili rolera.
  Preporuka: gel olovka/roler/flomaster. Za običnu hemijsku dodati teg na klizač – ali onda elektromagnet diže više.
- Oblik kraja klipa (poprečna rupa / navoj) razlikuje se od proizvođača do proizvođača – kuku prilagoditi komadu.
- Raspored džampera za kloniranje i oznaka „Z+“ = D11 važe za uobičajeni CNC Shield V3; proveriti na svojoj pločici
  multimetrom pre priključenja.
- vpype profil i GRBL vrednosti su polazne, neisprobane.
- Posle rada olovka ostaje spuštena (bez struje je dole): program je na kraju vraća u HOME, koji je van papira.
- **Rezerva ako elektromagnet ne zadovolji:** mikro servo SG90 sa polugom (tada firmver „grbl-servo“). Mehanika klizača
  ostaje ista.

## 9. Sledeći koraci

- Štampani delovi postoje kao prvi STL (`model3d/stl/`), bez probne štampe; uskladiti sa izmerenim delovima.
- Posle nabavke elektromagneta: izmeriti silu i struju, pa zaključati hod i težinu klizača.
