# Born a King · grandMA3

Plugin pentru grandMA3 care construiește tot concertul: 133 de cue-uri cu niveluri, culori și timpi, generate din schița 3D.

**Rulați-l întâi pe grandMA3 onPC (gratuit), nu direct pe consolă.** Dacă merge pe onPC, salvați showfile-ul și îl încărcați pe consolă.

## 1. Patch (de mână)

Puneți corpurile cu ID-urile astea. Dacă aveți deja alt patch, schimbați tabelul `ID` de la începutul fișierului `BornAKing.lua`.

| Corpuri | Fixture ID |
|---|---|
| ST1–ST6 (statice) | 101–106 |
| Z1–Z12 (zoom) | 201–212 |
| P1–P7 (paruri truss spate) | 301–307 |
| R1–R6 (spate cor) | 311–316 |
| T1–T6 (colțuri spate, tavan) | 401–406 |
| F1–F6 (podea spate orchestră/trupă) | 501–506 |
| B1–B3 (spate LED) | 511–513 |
| W1–W4 (pereți) | 521–524 |

## 2. Culori (de mână, ~5 min)

Selectați toate corpurile color și salvați din color picker:

| Preset | Culoare | Hex |
|---|---|---|
| 4.1 | auriu | #FFAB26 |
| 4.2 | verde regal | #0FA862 |
| 4.3 | albastru închis | #2038C8 |
| 4.4 | roșu | #E5142B |
| 4.5 | alb | #F2F5FF |
| 4.6 | mov | #7A2BD1 |

Puneți-le pe preseturi universale sau globale, ca să meargă pe toate tipurile de corpuri.

## 3. Pluginul

Aveți două variante:

- Copiați `BornAKing.xml` și `BornAKing.lua` în folderul de pluginuri din biblioteca grandMA3 (pe Windows, de obicei `C:\ProgramData\MALightingTechnology\gma3_library\datapools\plugins`). Apoi, în pool-ul Plugins: Import și alegeți BornAKing.
- Sau creați un plugin nou în pool-ul Plugins, deschideți-l cu Edit, adăugați o componentă Lua și lipiți tot conținutul din `BornAKing.lua`.

Porniți pluginul. La final scrie `BornAKing: gata. Erori: N`. Dacă N nu e 0, Command Line History arată exact ce comandă a picat.

## Ce creează

- **Grupuri 1–15 și 20:** statice, zoom soliști, zoom cor, paruri, impare și pare, tavan, podea, spate LED, pereți, Flash S, Flash D, Toate.
- **Sequence 101 „Born a King”:** toate cue-urile, fiecare cu starea completă, deci tracking-ul nu strică nimic.
  - Numerele de cue sunt cele din foaia de cue-uri. Sub-cue-urile au două zecimale, ca să rămână în ordine: 4a = 4.01, 4b = 4.02 … 4t = 4.20.
- **Sequence 102 „Flash S”** (T1–T3 + Z1–Z3) și **103 „Flash D”** (T4–T6 + Z10–Z12):
  - le puneți pe executori și folosiți butonul Flash, pentru S, D, S, D din intro;
  - nivelul îl reglați din fader.

## Patch-ul sălii (schema „Poli” + poze, 9 dec) + PAR-urile noastre

57 de corpuri ale sălii + cele 16 PAR-uri ale noastre, doar pe scenă (6 în spatele corului, 3 în spatele orchestrei și trupei, 4 în cușca tobei, 3 în spatele ecranului LED).
Fiecare nume din schiță (ST1, Z3, P1…) e legat în plugin de unul sau mai multe corpuri reale, prin tabelul `ID`.
Adresele sălii sunt din schema ei (univers.adresă). Moduri: FOS 600 Hex și ADJ Focus Spot Three Z pe 18 canale, ArtFox BeamWash19E pe 20 de canale (după pasul adreselor din schemă: de verificat), halogenele pe 1 canal. PAR-urile noastre: adresa și modul se stabilesc la sală, pe un univers liber.

| FID | Nume | Tip | Canale | Adresă | Unde e | Rol |
|---|---|---|---|---|---|---|
| 101 | ST1a | Ciclorama 2kW (halogen) | 1 | 2.99 | FOH, stânga | lumină albă de față (ST1) |
| 102 | ST1b | Ciclorama 2kW | 1 | 2.100 | FOH | ST1 |
| 103 | ST2a | Ciclorama 2kW | 1 | 2.101 | FOH | ST2 |
| 104 | ST2b | Ciclorama 2kW | 1 | 2.102 | FOH | ST2 |
| 105 | ST5a | Ciclorama 2kW | 1 | 2.111 | FOH | ST5 |
| 106 | ST5b | Ciclorama 2kW | 1 | 2.112 | FOH | ST5 |
| 107 | ST6a | Ciclorama 2kW | 1 | 2.113 | FOH | ST6 |
| 108 | ST6b | Ciclorama 2kW | 1 | 2.114 | FOH, dreapta | ST6 |
| 111 | ST3a | PC 2kW (halogen) | 1 | 2.97 | FOH, stânga | lumină pe soliștii din stânga (ST3) |
| 112 | ST3b | PC 2kW | 1 | 2.106 | FOH, centru-stânga | ST3 |
| 113 | ST4a | PC 2kW | 1 | 2.108 | FOH, centru-dreapta | lumină pe soliștii din dreapta (ST4) |
| 114 | ST4b | PC 2kW | 1 | 2.115 | FOH, dreapta | ST4 |
| 201 | Z2 | ArtFox BeamWash19E (mobil) | 20 | 2.131 | FOH | cor stânga (Z2) |
| 202 | Z3 | ArtFox BeamWash19E (mobil) | 20 | 2.151 | FOH | solist Z3: Ligia |
| 203 | Z4 | ArtFox BeamWash19E (mobil) | 20 | 2.171 | FOH | cor (Z4) |
| 204 | Z5 | ArtFox BeamWash19E (mobil) | 20 | 2.191 | FOH | solist Z5: Cristi |
| 205 | Z6 | ArtFox BeamWash19E (mobil) | 20 | 2.211 | FOH | solist Z6: Emi |
| 206 | Z7 | ArtFox BeamWash19E (mobil) | 20 | 2.231 | FOH | solist Z7: Naomi |
| 207 | Z8 | ArtFox BeamWash19E (mobil) | 20 | 2.251 | FOH | solist Z8: Olivia |
| 208 | Z9 | ArtFox BeamWash19E (mobil) | 20 | 2.271 | FOH | cor (Z9) |
| 209 | Z10 | ArtFox BeamWash19E (mobil) | 20 | 2.291 | FOH | solist Z10: Ștefan / Abel |
| 210 | Z11 | ArtFox BeamWash19E (mobil) | 20 | 2.311 | FOH | cor dreapta (Z11) |
| 221 | Z1 | FOS 600 Hex (mobil) | 18 | 2.331 | FOH, capătul stâng | accente din lateral (Z1) |
| 222 | Z12 | FOS 600 Hex (mobil) | 18 | 2.349 | FOH, capătul drept | accente din lateral (Z12) |
| 301 | P1 | FOS 600 Hex (mobil) | 18 | 1.145 | bara 2 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 302 | P1 | FOS 600 Hex (mobil) | 18 | 1.199 | bara 1, fundal | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 303 | P1 | FOS 600 Hex (mobil) | 18 | 1.37 | bara 3 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 304 | P1 | FOS 600 Hex (mobil) | 18 | 1.217 | bara 4, față | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 305 | P2 | FOS 600 Hex (mobil) | 18 | 1.55 | bara 3 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 306 | P2 | FOS 600 Hex (mobil) | 18 | 1.1 | bara 4 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 307 | P3 | FOS 600 Hex (mobil) | 18 | 1.73 | bara 3 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 308 | P4 | FOS 600 Hex (mobil) | 18 | 1.163 | bara 2, centru | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 309 | P5 | FOS 600 Hex (mobil) | 18 | 1.91 | bara 3 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 310 | P6 | FOS 600 Hex (mobil) | 18 | 1.109 | bara 3 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 311 | P6 | FOS 600 Hex (mobil) | 18 | 1.19 | bara 4 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 312 | P7 | FOS 600 Hex (mobil) | 18 | 1.181 | bara 2 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 313 | P7 | FOS 600 Hex (mobil) | 18 | 1.253 | bara 1, fundal | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 314 | P7 | FOS 600 Hex (mobil) | 18 | 1.127 | bara 3 | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 315 | P7 | FOS 600 Hex (mobil) | 18 | 1.235 | bara 4, față | culoare pe scenă de sus; se mișcă la cele 4 momente |
| 321 | P2 | ADJ Focus Spot Three Z (mobil) | 18 | 1.271 | bara 3 | efecte; culoare de pe roată |
| 322 | P2 | ADJ Focus Spot Three Z (mobil) | 18 | 1.343 | bara 2 | efecte; culoare de pe roată |
| 323 | P3 | ADJ Focus Spot Three Z (mobil) | 18 | 1.289 | bara 3 | efecte; culoare de pe roată |
| 324 | P4 | ADJ Focus Spot Three Z (mobil) | 18 | 1.307 | bara 3 | efecte; culoare de pe roată |
| 325 | P5 | ADJ Focus Spot Three Z (mobil) | 18 | 1.325 | bara 3 | efecte; culoare de pe roată |
| 326 | P5 | ADJ Focus Spot Three Z (mobil) | 18 | 1.361 | bara 2 | efecte; culoare de pe roată |
| 401 | T2a | PC 1kW (halogen) | 1 | 2.4 | bara 1 | lumină caldă de sus (T, „auriu”) |
| 402 | T2b | PC 1kW (halogen) | 1 | 2.7 | bara 1 | lumină caldă de sus (T, „auriu”) |
| 403 | T5a | PC 1kW (halogen) | 1 | 2.9 | bara 1 | lumină caldă de sus (T, „auriu”) |
| 404 | T5b | PC 1kW (halogen) | 1 | 2.12 | bara 1 | lumină caldă de sus (T, „auriu”) |
| 405 | T1 | PC 1kW (halogen) | 1 | 2.50 | bara 3 | lumină caldă de sus (T, „auriu”) |
| 406 | T3 | PC 1kW (halogen) | 1 | 2.55 | bara 3 | lumină caldă de sus (T, „auriu”) |
| 407 | T4 | PC 1kW (halogen) | 1 | 2.57 | bara 3 | lumină caldă de sus (T, „auriu”) |
| 408 | T6 | PC 1kW (halogen) | 1 | 2.62 | bara 3 | lumină caldă de sus (T, „auriu”) |
| 521 | T1 | FOS 600 Hex (mobil) | 18 | 2.367 | balcon spate, stânga | tavanul sălii, auriu (în intro: pereții laterali) |
| 522 | T2 | FOS 600 Hex (mobil) | 18 | 2.385 | balcon spate, stânga | tavanul sălii, auriu (în intro: pereții laterali) |
| 523 | T4 | FOS 600 Hex (mobil) | 18 | 2.403 | balcon spate, dreapta | tavanul sălii, auriu (în intro: pereții laterali) |
| 524 | T5 | FOS 600 Hex (mobil) | 18 | 2.421 | balcon spate, dreapta | tavanul sălii, auriu (în intro: pereții laterali) |
| 601 | R1 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele corului | contra-lumină colorată pe cor |
| 602 | R2 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele corului | contra-lumină colorată pe cor |
| 603 | R3 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele corului | contra-lumină colorată pe cor |
| 604 | R4 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele corului | contra-lumină colorată pe cor |
| 605 | R5 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele corului | contra-lumină colorată pe cor |
| 606 | R6 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele corului | contra-lumină colorată pe cor |
| 611 | F1 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele orchestrei și trupei | culoare pe orchestră și trupă |
| 612 | F2 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele orchestrei și trupei | culoare pe orchestră și trupă |
| 613 | F5 | PAR-ul nostru | ? | de stabilit | pe podea, în spatele orchestrei și trupei | culoare pe orchestră și trupă |
| 621 | B1 | PAR-ul nostru | ? | de stabilit | în spatele ecranului LED | contur, ca scena să nu fie neagră |
| 622 | B2 | PAR-ul nostru | ? | de stabilit | în spatele ecranului LED | contur, ca scena să nu fie neagră |
| 623 | B3 | PAR-ul nostru | ? | de stabilit | în spatele ecranului LED | contur, ca scena să nu fie neagră |
| 631 | Tobe1 | PAR-ul nostru | ? | de stabilit | în cușca tobei | culoare pe baterie (merge cu F3/F4, la intensitate redusă ca să nu orbească bateristul) |
| 632 | Tobe2 | PAR-ul nostru | ? | de stabilit | în cușca tobei | culoare pe baterie (merge cu F3/F4, la intensitate redusă ca să nu orbească bateristul) |
| 633 | Tobe3 | PAR-ul nostru | ? | de stabilit | în cușca tobei | culoare pe baterie (merge cu F3/F4, la intensitate redusă ca să nu orbească bateristul) |
| 634 | Tobe4 | PAR-ul nostru | ? | de stabilit | în cușca tobei | culoare pe baterie (merge cu F3/F4, la intensitate redusă ca să nu orbească bateristul) |

Nu sunt în schema sălii: cele 10 proiectoare clasice din turnurile laterale (din poze). Dacă sunt pe dimmere, se adaugă la ST3/ST4 ca lumină laterală pe soliști.
Halogenele (ST și PC-urile de 1 kW din T) nu fac culoare: pluginul le dă doar intensitate. T = cele 2 capete mobile din balcon pe fiecare parte (cu culoare) + PC-urile de 1 kW de pe bare. W (pereții laterali) nu mai există.
Pași: patch → preseturi de culoare 4.1–4.6 (FOS, BeamWash, PAR-urile noastre; ADJ pe roată) → preset 2.1 (focusul fiecărui corp mobil) și 2.2–2.4 (P spre tavan / sală / pereți) → `USE_POS = true` → rulezi pluginul.

## Pozițiile 3D

`Pozitii3D.lua` pune toate cele 50 de corpuri la pozițiile din schița 3D, cu unghiul fasciculului spre țintă. Se rulează la fel ca pluginul principal: `Lua "dofile('…/Pozitii3D.lua')()"`. Apoi, în fereastra 3D, dai Go pe cue-uri. Pozițiile rămân și după Change Fixture Type. Axe: X stânga–dreapta, Y spre fundul scenei (sala e pe Y negativ), Z în sus; în metri.

## Capete mobile P1–P7

P1–P7 se mișcă la 4 momente: God Rest refren final (spre tavan), Heavenly Hosts explozia din bridge (spre tavan), lovitura „Slava e a Ta!” din medley (scurt, sus în sală, peste capete) și Cu bucurie refrenul final (evantai pe pereți). Ca pluginul să le pună, fă preseturile de poziție **2.1 bază pe scenă, 2.2 spre tavan, 2.3 sus în sală, 2.4 evantai pe pereți** și schimbă `USE_POS = false` în `true` în capul fișierului. Revenirea la bază se face mereu cu cue-ul următor. Nu le îndrepta niciodată spre ochii publicului de la parter.

## Ce NU face pluginul

Astea rămân operatorului, și sunt scrise în numele cue-ului între paranteze drepte:

- efectele de respirație, val și shimmer (phasere pe un executor separat);
- flash-urile S și D bătute pe muzică;
- mișcarea P1–P7 spre public din intro;
- unghiul de zoom;
- spoturile de urmărire;
- lumina de sală;
- ecranele LED, pe care le controlează altcineva.

Fișierul e generat din schița 3D. Dacă se schimbă cue-uri sau culori în schiță, se regenerează, nu se editează de mână.
