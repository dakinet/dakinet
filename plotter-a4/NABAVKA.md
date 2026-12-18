# Ploter A4 – nabavka u Srbiji (stanje 2026-12-18)

**Sve cene su iz rezultata pretrage, ne sa otvorenih stranica** – neke keširane stranice su stare 1–2 godine.
Zalihe i cene potvrditi u korpi pre plaćanja. Cene su u RSD sa PDV-om.

## Korpa 1 – Mehatron.rs (mehanika + elektronika, najveći deo)

| Deo | Kol. | Cena/kom | Link |
|---|---|---|---|
| Step motor NEMA17 42×40, 1,68 A | 3 | ~1.440 | https://mehatron.rs/step-motor-nema-17-42x40-168a-36kgcm |
| Remenica GT2 20 zuba, otvor 5, kaiš 6 mm | 3 | 300–420 | https://mehatron.rs/remenica-2gt |
| Zatezni točkić GT2 20 zuba sa ležajem, otvor 5 | 3 | 240–360 | https://mehatron.rs/remenica-2gt |
| Zupčasti kaiš 2GT 6 mm, **otvoreni, na metar** | 3 m | ? | https://mehatron.rs/zupcasti-kais-2gt-sirine-6mm-guma |
| Profilisana šina MGN12 + kolica (300 mm ×2, 400 mm ×1) | 3 | ? | https://mehatron.rs/profilisana-sina-mgn12 |
| Linearni ležaj LM6UU | 2 | ~120 | https://mehatron.rs/linearni-lezaj-lm6uu |
| Kaljena vođica Ø6 (iseći 2 × 72 mm) | 1 | ~1.080 (nejasno za koju dužinu) | https://mehatron.rs/linearne-vodjice |
| Arduino UNO R3 (CH340G) | 1 | ~1.560 | https://mehatron.rs/arduino-uno-r3-mikrokontroler-sa-ch340g-cipom |
| CNC Shield V3 | 1 | ~420 | https://mehatron.rs/arduino-drajver-cnc-shield-v3-za-a4988 |
| Drajver A4988 sa hladnjakom | 3 | ~300 | https://mehatron.rs/arduino-a4988-drajver-step-motora-sa-hladnjakom |
| Mikroprekidač (krajnji) | 2 | ~120 | potražiti na sajtu |

Rezerva za šine MGN12 sa klizačem MGN12-H: CNC shop, komplet 4.700–7.100 po dužini (400 mm je bio označen „nema na stanju“):
https://www.cncshop.rs/delovi-i-oprema-za-cnc-masine/linearna-mehanika/linearne-vodjice-i-lezajevi/mgn12-lezaj-sa-vodjicom/

## Korpa 2 – Elektromodul.rs (elektromagnet i sitna elektronika)

| Deo | Kol. | Cena/kom | Link |
|---|---|---|---|
| Elektromagnet JF-0530B 12 V, 5 N, hod 10 mm | 1 (uzmi 2) | ~600 | https://elektromodul.rs/jf-0530b-dc-elektromagnet-na-potezanje-i-guranje/ |
| MOSFET **IRLZ44N** (logic-level; ne IRFZ44N) | 1 | ~100 | https://elektromodul.rs/komponente-za-samoizgradnju/poluprovodnicki-elementi/ |
| Dioda 1N5819 ili 1N4007, otpornici 220 Ω i 10 kΩ | po 1 | sitno | isti sajt |
| Napajanje 12 V / 5 A | 1 | ? | nije nađeno u pretrazi – bilo koja prodavnica elektronike |

## Korpa 3 – Al profil 20×20 sečen po meri

Poručuje se upitom (mejl/telefon), ne korpom:

- https://konstruktivniprofili.rs/proizvod/aluminijumski-profili-clak-20x20-s/
- https://mikomi.rs/en/prodavnica/kategorija-artikla/aluminum-profile-20x20-clak20/ (šipka 3 m, besplatno sečenje, avans)

Tekst upita:

> Poštovani, molim ponudu za aluminijumski profil CLAK 20×20, sečen po meri:
> 2 kom × 400 mm, 2 kom × 420 mm, 1 kom × 460 mm (ukupno 2,1 m), tolerancija ±0,5 mm, rez pod 90°.
> Uz to: 4 ugaonika 20×20 sa vijcima, T-matice M5 (10 kom) i T-matice M3 (30 kom) za taj profil.
> Molim i podatak o širini žleba i prečniku centralne rupe. Dostava kurirskom službom. Hvala.

## Lokalno

- Ploča 600×400×18 (iverica/šperploča) – stolar ili stovarište pločastog materijala.
- Vijci M3/M4/M5, matice, podloške – gvožđara.
- Štampani delovi – modeli još ne postoje (vidi README §9).

## Okvirni zbir

| Stavka | RSD |
|---|---|
| Motori, remenice, zatezači, kaiš | ~6.500 |
| Šine MGN12 ×3 (najskuplja stavka; po cenama CNC shop-a) | ~15.000–18.000 |
| Elektronika (UNO, shield, drajveri, elektromagnet, sitno) | ~4.500 |
| Ležaji i šipka Ø6 | ~1.500 |
| Profil, ugaonici, T-matice, ploča, vijci, napajanje | nepoznato, procena 5.000–8.000 |
| **Ukupno** | **~33.000–38.000 RSD (≈ 280–330 €)** |

Ranija procena u README (80–130 €) bila je preniska – važi za nabavku iz Kine, ne za domaće cene šina.

**Ušteda:** šine MGN12 su pola budžeta. Jeftinija varijanta su okrugle kaljene vođice Ø8 + ležaji LM8UU
(traži izmenu konstrukcije mosta i kolica) ili MGN12 sa AliExpress-a (~15 € po komadu, čekanje 2–4 nedelje).
