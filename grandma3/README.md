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
  - Numerele de cue sunt cele din foaia de cue-uri. Sub-cue-urile au zecimale: 4a = 4.1, 4b = 4.2 … 4i = 4.9, 4j = 4.91, 4k = 4.92, 4l = 4.93, 4m = 4.94.
- **Sequence 102 „Flash S”** (T1–T3 + Z1–Z3) și **103 „Flash D”** (T4–T6 + Z10–Z12):
  - le puneți pe executori și folosiți butonul Flash, pentru S, D, S, D din intro;
  - nivelul îl reglați din fader.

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
