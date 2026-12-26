# FLUXLINGS — specyfikacja projektu v0.1

**Data:** 2026-09-26 · **Status:** projekt zatwierdzony sekcjami w rozmowie, czeka na przegląd całości
**Platforma:** Roblox · Rojo + Luau · solo dev + Claude
**Robocza nazwa gry:** Fluxlings (tytuł na premierę do ustalenia, §12)

Jak czytać: §0 to lista podjętych decyzji. §1–§8 opisują grę, §9 technikę, §10 treść pierwszej wersji, §11 plan wydania. Wszystkie liczby oznaczone *(tunable)* są wartościami startowymi. Stroimy je symulacją ekonomii (`tools/econ_sim.py`) i playtestami, a nie na oko.

Research, na którym stoi ten dokument (ze źródłami), leży w `research/`:

| Plik | Zawartość |
|---|---|
| `pogo_mechanics.md` | mechanika Pokémon GO z liczbami |
| `roblox_market.md` | rynek, ceny, zasady Robloxa, ryzyko IP |
| `roblox_tech.md` | technika: streaming, pipeline modeli, dane, MCP |
| `hud_ux.md` | HUD, mapa, index, wireframe'y |

---

## 0. Log decyzji

| # | Decyzja | Dlaczego |
|---|---|---|
| D1 | Gra po **angielsku**, dokumenty po polsku | cały rynek Robloxa + auto-tłumaczenie |
| D2 | Stworki nazywają się **Fluxlings** | „Poks” jest za blisko znaku POKÉ. Wildkin, Evolings, Critlings i Glimmer są zajęte. |
| D3 | Walki **real-time jak w Pokémon GO**: tap, specjalny, unik | działa na telefonie, a ten sam system obsłuży bossów co-op |
| D4 | Startery: **Plant / Fire / Water** (Budgolin, Pandle, Dewbara) | czysty trójkąt, lód wchodzi później |
| D5 | **Łapanie = wygrana walka.** Bez rzucania, bez latarni, bez procentów szansy. | Decyzja właściciela. Omija patent Nintendo („rzut kulką + przywołanie z kulki”). Nic losowego nie jest na sprzedaż. |
| D6 | **Owocki przed walką osłabiają dzikiego stworka** | pomysł właściciela: stworek staje się łatwiejszy i dostaje debuffy |
| D7 | **Bossy świata** na arenie, według harmonogramu, co-op dla całego serwera | tak robią największe gry Robloxa |
| D8 | **Strażnicy biomów** otwierają kolejne strefy i dają odznaki | cel na każdy etap, jak sale w Pokémonach |
| D9 | Lekka fabuła przez questy | nowy gracz wie, co robić, a to podnosi retencję |
| D10 | Dzień/noc i pogoda **zmieniają spawny i siłę typów** | tanie w zrobieniu, daje powód do powrotów |
| D11 | Wymiana między graczami **po premierze** | bezpieczne okno wymiany wymaga dopracowania |
| D12 | **Mała premiera** (1 region), potem update co 1–2 tygodnie | ranking Robloxa premiuje retencję z 28 dni |
| D13 | Monetyzacja **tylko o stałym efekcie**, bez losowania | Paid Random Items (2026-05-26), dostęp do promocji na stronie Buy Robux |
| D14 | Twój towarzysz **chodzi obok ciebie**, a nie siedzi w kulce | patent + klimat |
| D15 | Każdy niezłapany gatunek to w indeksie **czarna sylwetka**, po złapaniu jest w kolorze | pomysł właściciela |

---

## 1. Wizja

**Jedno zdanie:** *Pokémon GO na Robloxie. Chodzisz po dużym, żywym świecie, oswajasz Fluxlingi, wygrywając z nimi walki, ewoluujesz je za cukierki i bijesz bossów ze wszystkimi na serwerze.*

**Cztery filary** (każda funkcja musi wzmacniać przynajmniej jeden):

1. **Szukaj.** Świat pełen widocznych stworków, pogoda i pora dnia zmieniają to, kto wychodzi.
2. **Walcz, żeby oswoić.** Krótkie, zręcznościowe walki z przewagą typów i owocków.
3. **Zbieraj i ewoluuj.** Index sylwetek do zapełnienia, cukierki, ulepszenia i shiny.
4. **Grajcie razem.** Bossowie świata, na których schodzi się cały serwer.

**Zasada platformowa: telefon jest platformą nr 1** (prośba właściciela, 2026-09-26). Każdą funkcję projektujemy najpierw pod dotyk i mały ekran, a potem rozszerzamy na PC i pad. Znaczy to:
- sterowanie walką i łapaniem działa jednym kciukiem;
- HUD omija strefy kciuków (§7.1);
- budżety wydajności liczymy dla taniego Androida (§9.9);
- **każdy kamień milowy kończy się testem na prawdziwym telefonie.** Właściciel odpala testowe miejsce w aplikacji Roblox; do tego Device Emulator w Studio.

**Luka na rynku** (`research/roblox_market.md` §1, §5.4; dane z API Robloxa z 2026-09-26):
- Na Robloxie nie ma gry w stylu GO.
- Pokémon-like'i są małe: Evomon ok. 5,7k CCU, Catch a Brainrot 6,1k, Doodle World 1,3k, Loomian Legacy 323 i spada.
- Ride A Pet, gra „idź po mapie i znajdź stworki”, trzyma 206–236k CCU pięć miesięcy po premierze.
- Nikt nie łączy eksploracji z ewolucją za cukierki i bossami co-op.

---

## 2. Pętle gry

### 2.1 Minuta po minucie
1. Idziesz przez biom i widzisz dzikie Fluxlingi. Kolorowe, animowane, z dymkiem nad głową.
2. Klikasz jednego (albo `E` / `X` na padzie) i otwiera się **ekran przed walką** (§5.1).
3. Opcjonalnie dajesz owocek, który go osłabia (§5.2), i klikasz **Fight**.
4. Walka trwa 10–90 s zależnie od rzadkości (§5.3).
5. Po wygranej przychodzi „Bonded!”:
   - cukierki gatunku, pył i XP;
   - przy nowym gatunku **sylwetka w indeksie zmienia się w kolor** na ekranie.
6. Ewolucja albo ulepszenie z menu.

### 2.2 Sesja (cel: 15–20 min)
- 3 questy dzienne, bonus za pierwszą więź dnia i seria 7 dni.
- Boss świata co godzinę. Licznik jest widoczny na HUD i na mapie.
- Strażnik biomu jako cel etapu.
- Prognoza pogody na 4 h mówi, które gatunki będą częściej wychodzić.

### 2.3 Długi termin
- Skompletowanie indeksu (z nagrodami za każdy biom) i shiny.
- Esencje bossa dają gwarantowane oswojenie legendy.
- Sezony (Season Pass) i nowe regiony w update'ach.

### 2.4 Pierwsze 10 minut (FTUE)
Bez ścian tekstu. Nowe rzeczy pokazujemy przez działanie.

| Czas | Co się dzieje |
|---|---|
| 0–20 s | Spawn w Mossford. Keeper Hazel pozwala wybrać startera: trzy stworki stoją na podestach, klikasz jednego. |
| 20–60 s | ok. 15 studów dalej stoi gwarantowany, słaby Thumplet, a nad nim skacze strzałka. Pierwsza walka ma nakładkę z podpowiedziami: „tap = atak”, „świeci na żółto → unik”, „pasek pełny → specjalny”. Wygrana jest gwarantowana: dziki ma −50% HP. |
| Po wygranej | Animacja „NEW SPECIES” z sylwetką zamieniającą się w kolor. Przycisk Index dostaje znaczek NEW. Jeśli gracz nie otworzy indeksu w 20 s, pojawia się podskakująca strzałka. |
| 2–4 min | Drugi dziki jest trudniejszy (żółty). Kontekstowy samouczek owocka: „Nakarm Sourberry: −25% obrony”. |
| 3–5 min | Strzałka „Track” prowadzi do pierwszej kapliczki. Po dotknięciu: „Fast travel unlocked” i nauka mapy (M albo tap w minimapę). |
| 5–10 min | Poziomy 2–5 wpadają szybko (niskie progi, §6.1). Pojawia się chip strażnika łąk. Odblokowują się Team i Evolve. |

---

## 3. Świat — region 1: Hearthvale

### 3.1 Układ
- **Rozmiar:** ok. 2400 × 2400 studów, wyśrodkowany w (0,0) *(tunable)*.
  - Przejście w poprzek zajmuje ok. 2,5 min pieszo (16 studów/s).
  - Limit techniczny to 8192², więc jest miejsce na kolejne regiony (`research/roblox_tech.md` §1.3).
- **Mossford**, miasteczko startowe w centrum:
  - spawn, Keeper Hazel (NPC questów), ognisko leczenia;
  - Den (magazyn), sklep za monety i Robuxy;
  - fizyczny posąg Indexu (klik otwiera index), tablica bossów, wejście do **Cloudring Colosseum** (areny bossa świata).
- **Drogi.** Trzy drogi wychodzą z miasteczka do biomów. Drogi to fizyczne ścieżki w terenie (materiał + dekoracje) i są narysowane na mapie.
- **Biomy:**

  | Biom | Poziomy dzikich | Typy | Charakter | Zablokowany do… |
  |---|---|---|---|---|
  | Clover Meadows | 1–10 | Beast, Wind, Electric | łąki, koniczyna, pagórki, krzaki owoców | — (start) |
  | Mirror Lake | 8–18 | Water, Spirit, Ice | jezioro, trzciny, oszroniony brzeg z mgłą | pokonania Mossbruina (odznaka 1) |
  | Ember Hills | 15–25 | Fire, Metal | wulkaniczne wzgórza, jaskinie, gejzery | pokonania Heronmere'a (odznaka 2) |

- **Każdy biom ma:**
  - 3–5 **habitatów**, czyli stref spawnu z własną tabelą gatunków;
  - 2 **kapliczki** (fast travel, odkrywane dotknięciem);
  - **arenę strażnika** na granicy z następnym biomem;
  - landmark widoczny z daleka;
  - krzaki owoców (zbieranie co 10 min na gracza).
- **Wejście do biomu:** baner u góry ekranu na 2,5 s, np. `MIRROR LAKE · Lv 8–18 · Water / Spirit / Ice`. Przy pierwszej wizycie dodatkowo toast „Zone discovered” i znacznik na mapie. Jeśli gracz jest 5+ poziomów poniżej zakresu, pojawia się bursztynowy chip „Creatures here are Lv 8+”.

### 3.2 Spawny
- **Spawny są wspólne i widoczne dla wszystkich na serwerze, ale oswojenie jest osobne dla każdego gracza** (model GO). Gdy oswoisz stworka, znika tylko dla ciebie; inni nadal mogą go spotkać. Brak podkradania, a świat wygląda na żywy.
- **Serwer trzyma spawny jako dane** (§9.4), klienci je renderują. Habitat ma do **8 aktywnych spawnów**, spawn żyje 3–5 min, a nowy pojawia się po 30–60 s *(tunable)*.
- **Losowanie spawnu:** gatunek z wagami habitatu × modyfikatory pogody i pory dnia.
  - **Alfa:** 2% dla gatunków, które mogą nią być.
  - **Shiny:** 1/450 niezależnie *(tunable)*.
- **Poziom dzikiego:** `losowo(biom.min, min(biom.max, poziomGracza + 2))`. Alfa ma +5 ponad maksimum biomu. Nowi gracze automatycznie trafiają na łatwiejszych.
- **Walka z widocznym spawnem** tworzy lokalną kopię bojową w tym miejscu; dla innych oryginał dalej chodzi.

### 3.3 Dzień, noc i pogoda
- **Doba trwa 20 min:** 15 min dnia i 5 min nocy *(tunable)*. Nocą pojawiają się gatunki nocne (np. Glowisp).
- **Pogoda jest globalna i deterministyczna** (liczona z godziny UTC, więc wszędzie ta sama), zmienia się co 60 min. Dzięki temu prognoza na 4 h zawsze się sprawdza.

  | Pogoda | Wzmocnione typy |
  |---|---|
  | Sunny | Fire, Plant, Earth |
  | Cloudy | Beast, Metal |
  | Rain | Water, Electric |
  | Windy | Wind |
  | Fog | Spirit, Ice |

  Każdy z 10 typów ma dokładnie jedną pogodę wzmacniającą.

- **Efekt wzmocnienia:** ×2 do wagi spawnu tych typów, +25% pyłu i ×1,2 do obrażeń ich ataków (§5.3) *(tunable)*.

---

## 4. Fluxlingi

### 4.1 Typy (10) i tabela skuteczności
Typy: **Plant, Fire, Water, Ice, Electric, Earth, Wind, Metal, Beast, Spirit**.

- **Mnożniki jak w GO:** super skuteczny ×1,6, odporność ×0,625, bez immunitetów.
- **Podwójne typy mnożą się** (zakres ×0,39–×2,56). Na start prawie wszystkie gatunki mają jeden typ.
- **Balans jest policzony** (`research/pogo_mechanics.md` §5.4): każdy typ mieści się w −0,0375…+0,060 netto, startery w −0,023 / +0,023 / 0,000.

Wiersz = typ atakujący, kolumna = broniący, `·` = ×1:

| Atk \ Def | Plant | Fire | Water | Ice | Electric | Earth | Wind | Metal | Beast | Spirit |
|---|---|---|---|---|---|---|---|---|---|---|
| **Plant** | 0.625 | 0.625 | **1.6** | · | · | **1.6** | · | 0.625 | · | · |
| **Fire** | **1.6** | 0.625 | 0.625 | **1.6** | · | 0.625 | · | **1.6** | · | · |
| **Water** | 0.625 | **1.6** | 0.625 | 0.625 | · | **1.6** | · | · | · | · |
| **Ice** | **1.6** | · | · | 0.625 | · | **1.6** | **1.6** | 0.625 | · | · |
| **Electric** | 0.625 | · | **1.6** | · | 0.625 | 0.625 | **1.6** | · | · | · |
| **Earth** | 0.625 | **1.6** | · | · | **1.6** | 0.625 | 0.625 | **1.6** | · | · |
| **Wind** | **1.6** | · | · | · | 0.625 | 0.625 | 0.625 | 0.625 | **1.6** | · |
| **Metal** | · | · | 0.625 | **1.6** | 0.625 | · | · | 0.625 | · | **1.6** |
| **Beast** | · | · | · | **1.6** | · | **1.6** | 0.625 | **1.6** | 0.625 | 0.625 |
| **Spirit** | · | · | · | · | · | · | · | 0.625 | **1.6** | **1.6** |

Ściąga dla graczy (ekran pomocy):
- *Plant pije Water i rozsadza Earth.*
- *Fire pali Plant, topi Ice i miękczy Metal.*
- *Water gasi Fire.*
- *Ice mrozi Plant, Wind i Earth.*
- *Electric razi Water i Wind.*
- *Earth uziemia Electric i zasypuje Fire i Metal.*
- *Wind szarpie Plant i nęka Beast.*
- *Metal łamie Ice i Spirit.*
- *Beast miażdży Ice, Metal i Earth.*
- *Spirit nawiedza Beast i inne Spirit.*

### 4.2 Statystyki i wzory
- **Staty bazowe** gatunku: Atak, Obrona i HP (Stamina), w skali podobnej do GO *(tunable)*.
- **Geny (IV):** 0–15 na każdy stat, losowane przy oswojeniu. W grze widać je jako ocenę 0–3 gwiazdki.
  - Alfa i boss mają minimum 10.
  - **Startery (darmowy i z Starter Trio) mają stałe 10/10/10.**
- **Poziom:** 1–30 w MVP.
  - **Mnożnik poziomu:** `CPM(L) = 0.10 + 0.63 · ((L−1)/29)^0.8` *(tunable)*.
  - **Staty efektywne:** `Atk = (bazaAtk + genA) · CPM`, analogicznie Obrona. `HPmax = floor((bazaHP + genH) · CPM)`, minimum 10.
- **Power** (jedna liczba siły, jak CP w GO): `floor((bazaAtk+genA) · √(bazaDef+genD) · √(bazaHP+genH) · CPM² / 10)`, minimum 10.
- **Maksymalny poziom Fluxlinga:** `min(poziomGracza + 2, 30)`.

### 4.3 Rzadkość, Alfy i shiny
| Rzadkość | Siła (suma statów bazowych, stage 1) | Udział w spawnach | Pył za oswojenie | Mnożnik HP w dziczy |
|---|---|---|---|---|
| Common | 250–330 | ok. 60% | 100 | ×1,0 |
| Uncommon | 330–400 | ok. 25% | 150 | ×1,2 |
| Rare | 400–480 | ok. 12% | 250 | ×1,5 |
| Epic | 480–560 | ok. 3% | 400 | ×1,8 |
| Legendary | boss | tylko bossowie | — | — |

Zasada właściciela: **im mocniejszy, tym rzadszy.**

- **Alfa:**
  - 2% szansy dla wybranych gatunków;
  - rozmiar ×1,6, świecąca aura, poziom +5, geny minimum 10;
  - pył ×2, HP w dziczy ×2,5.
- **Shiny:**
  - 1/450 szansy (na eventach 1/25 dla wybranego gatunku) *(tunable)*;
  - zamiana palety (generator parametryczny, więc prawie zero pracy) i iskierki w świecie;
  - osobna zakładka w indeksie.

### 4.4 Ruchy
- Każdy Fluxling ma **1 szybki ruch i 1 specjalny**. Drugi specjalny odblokowuje się za pył i cukierki (10 000 pyłu + 25 cukierków dla linii starterów) *(tunable)*.
- **Archetypy szybkich ruchów** *(tunable)*:

  | Archetyp | Czas | Moc | Energia |
  |---|---|---|---|
  | Quick | 0,5 s | 5 | +5 |
  | Standard | 1,0 s | 10 | +8 |
  | Heavy | 1,5 s | 17 | +8 |
  | Charger | 1,0 s | 6 | +13 |

- **Ruchy specjalne:** Burst kosztuje 33 energii (moc 50), Strike 50 (moc 90), Ultimate 100 (moc 170) *(tunable)*.
- **Kryształy ruchów** (drop z walk: 5% common, 20% rare/alfa) losują nowy ruch z puli gatunku. Losowanie jest darmowe, nie za Robuxy.
- **Ruchy starterów** (nazwy własne):

  | Linia | Szybki | Specjalny | Ultimate od stage 3 |
  |---|---|---|---|
  | Budgolin | Leaf Flick (Plant, Quick) | Rolling Bramble (Plant, Strike) | Grove Quake (Plant) |
  | Pandle | Cinder Swipe (Fire, Standard) | Wick Blast (Fire, Burst) | Pyre Pillar (Fire) |
  | Dewbara | Bubble Pop (Water, Quick) | Geyser (Water, Strike) | Tidal Slam (Water) |

### 4.5 Cukierki, pył, ewolucja, ulepszanie
- **Cukierki gatunku:**
  - za oswojenie: 3 (stage 1), 5 (stage 2), 10 (stage 3);
  - Twinberry ×2, gamepass 2× Candy ×2;
  - za wypuszczenie: 1;
  - od towarzysza: 1 za każde 600 studów przejścia *(tunable)*.
- **Rare Candy** (uniwersalne, z bossów i questów) zamienia się na cukierki dowolnego gatunku.
- **Ewolucja:**
  - linie 3-etapowe: **25 → 100** cukierków;
  - linie 2-etapowe: **50**.
  - Poziom i geny zostają. Ruchy zmieniają się na domyślne nowego etapu. +500 XP.
  - Jeśli ewolucja rejestruje nowy gatunek, jest też animacja odkrycia w indeksie.
- **Ulepszenie o 1 poziom:** pył `round(120 · 1.13^(L−1))` + cukierki: 1 (L1–9), 2 (L10–19), 3 (L20–24), 4 (L25–29) *(tunable)*. Od 1 do 30 to razem ok. 31 000 pyłu, czyli ok. 200 oswojeń.

### 4.6 Towarzysz i drużyna
- **Drużyna bojowa:** 3 Fluxlingi. Slot 1 to **towarzysz**, który chodzi za tobą po świecie (widoczny dla innych). Zmiana w Team albo klawiszami 1–3.
- Towarzysz zbiera cukierki za dystans. W walce wchodzi pierwszy, pozostali przychodzą przez mały portal fluxa (bez kulek, D14).

### 4.7 Den (magazyn) i index
- **Den:**
  - **150 miejsc** na start; ulepszenia w §8; **twardy limit 3000** (5000 zdekodowanych stworków to ok. 3,7 MB pamięci serwera na gracza, zmierzone w review Task 5);
  - masowe wypuszczanie z filtrami (gatunek, Power, geny, duplikaty);
  - blokada ulubionych;
  - dostęp w Mossford i przy obozach (z każdego miejsca: gamepass Remote Storage).
- **Stany kafelka w indeksie:**

  | Stan | Wygląd |
  |---|---|
  | Niespotkany | czarna sylwetka + „???” |
  | Spotkany, niezłapany | czarna sylwetka + podpowiedź „gdzie i kiedy” (biom, pora, pogoda) |
  | Złapany | pełen kolor |

  Tło kafelka ma kolor rzadkości.
- **Nagrody w indeksie:**
  - nowy gatunek: +500 XP, +50 monet;
  - 100% gatunków biomu: tytuł, 3 Rare Candy i odznaka kosmetyczna.
- **Technika sylwetek:** portret PNG z przezroczystością i `ImageColor3 = czarny` (nie ViewportFrame; `research/hud_ux.md` §0.4).

---

## 5. Spotkanie i walka

### 5.1 Ekran przed walką
Otwiera się po kliknięciu dzikiego stworka z odległości do ok. 40 studów.

- **Kamera:** zbliżenie na stworka. Dotykowe przyciski Robloxa są ukryte (`GuiService.TouchControlsEnabled = false`).
- **Pokazujemy:**
  - imię (albo „???”, jeśli gatunek niezłapany), poziom, typ, rzadkość, znacznik Alfa lub Shiny;
  - **Trudność** jako kolor: stosunek Power dzikiego do Power twojego towarzysza z uwzględnieniem typów. Zielony < 0,8, żółty 0,8–1,2, czerwony > 1,2 *(tunable)*;
  - podpowiedź typu: „Water jest mocne przeciw niemu”.
- **Przyciski:**
  - **Owocek** (lewy dół, karuzela);
  - **FIGHT** (środek);
  - **Ucieczka** (lewy góra; przy rzadkich z potwierdzeniem).

### 5.2 Owocki (osłabiają dzikiego, D6)
Jeden owocek na spotkanie, działa przez całą walkę *(tunable)*.

| Owocek | Efekt | Skąd |
|---|---|---|
| Sourberry | −25% obrony dzikiego | krzaki, questy, sklep za monety |
| Dozeberry | dziki atakuje o 25% wolniej i dłużej się zastanawia | krzaki, questy, sklep za monety |
| Honeyberry | −20% HP dzikiego | krzaki, questy, sklep za monety |
| Twinberry | ×2 cukierki po oswojeniu | questy, sklep za monety |
| Golden Honeyberry | −20% HP, −25% obrony, −25% szybkości | bossy, questy, nagrody sezonu |

### 5.3 Zasady walki (wspólne dla dzikich, strażników i bossów)
- **Serwer liczy walkę w tickach po 0,5 s.** Klient wysyła tylko intencje (`Fast`, `Charged`, `Dodge`, `Switch`, `Flee`), a serwer je waliduje (§9.5). Klient animuje z wyprzedzeniem, ale serwer ma zawsze rację.
- **Sterowanie:**

  | Akcja | PC | Telefon | Pad |
  |---|---|---|---|
  | Szybki atak (ładuje energię) | LPM | tap | RT |
  | Specjalny (1, 2 albo 3 paski energii) | Q | przycisk | RB |
  | Unik | Spacja | swipe | A |
  | Zmiana stworka | 1–3 | portrety | D-pad |

  Szybkie ruchy mają stały czas, więc spamowanie nic nie daje.
- **Obrażenia:** `floor(0.5 · Moc · Atk_ef / Def_ef · STAB · Typ · Pogoda · Owocek) + 1`.
  - STAB ×1,2, pogoda ×1,2, typ według §4.1.
  - Energia: +0,5 za każdy 1 HP otrzymanych obrażeń (jak w GO).
- **Unik:** przeciwnik miga na żółto **0,7 s przed trafieniem**. Unik w tym oknie daje −75% obrażeń.
- **AI dzikiego:**
  - atakuje szybkim ruchem, między atakami robi pauzę 1,0–2,0 s;
  - specjalny z szansą 50%, gdy ma energię;
  - nie robi uników.
- **Zmiana stworka:** 1 s bez cooldownu w walkach z dzikimi; 10 s cooldownu u strażników i bossów.
- **Czas walki z dzikim:** 60 s (common/uncommon), 90 s (rare/epic), 120 s (alfa). Po czasie dziki ucieka.
- **Docelowa długość** (sprawdzana symulacją): common 10–20 s, rare 40–60 s, alfa 60–90 s.

### 5.4 Wygrana, przegrana, leczenie
- **Wygrana = oswojenie na 100%** (D5):
  1. animacja więzi: 3 pulsy światła i „Bonded!”;
  2. nagrody: cukierki (§4.5), pył (§4.3, +25% przy pogodzie), XP gracza (100; +500 za nowy gatunek, +300 za alfę), czasem kryształ ruchu;
  3. nowy gatunek: przejście sylwetka → kolor.
- **Przegrana** (cała drużyna ma 0 HP) **albo ucieczka:** dziki znika dla ciebie.
- **HP zostaje między walkami:**
  - regeneracja poza walką (pełne HP w 300 s);
  - ognisko w Mossford i w obozach leczy natychmiast i za darmo;
  - mikstury (50% / 100%) z questów i sklepu za monety.

### 5.5 Strażnicy biomów (D8)
- **Zasady:**
  - walka **solo** na arenie strażnika, z darmową powtórką. Arena jest fizycznym miejscem w świecie, ale każdy gracz walczy ze swoją kopią strażnika (renderowaną tylko u niego), więc kilka osób może walczyć naraz bez przeszkadzania sobie;
  - HP ×6, dwie fazy (poniżej 50% HP przyspiesza ataki i odpala duży atak z długim ostrzeżeniem), limit 180 s;
  - **nie da się ich oswoić.**
- **Nagroda za pierwszą wygraną:**
  - odznaka i otwarcie drogi do następnego biomu;
  - 1000 XP, 500 pyłu, 5 Rare Candy.
- **Kolejne wygrane:** 150 pyłu, monety i owocki (maksymalnie 3 dziennie).
- **Balans typów:** każdy starter ma jednego łatwego i jednego trudnego strażnika, a biom zawsze daje kontrę.

  | Strażnik | Typ | Łatwy dla | Trudny dla | Kontra z biomu |
  |---|---|---|---|---|
  | **Mossbruin** (łąki) | Plant | Pandle | Dewbara | Woolwisp (Wind bije Plant) |
  | **Heronmere** (jezioro) | Water | Budgolin | Pandle | Buzzbit (Electric bije Water) |
  | **Cinderam** (wzgórza) | Fire | Dewbara | Budgolin | Plattle (Water bije Fire) |

### 5.6 Boss świata (D7): Nimbuluga
- **Arena:** Cloudring Colosseum przy Mossford.
- **Harmonogram:** co godzinę o :00. W soboty o 18:00 czasu polskiego duża wersja „Giga”, ogłaszana przez Roblox Experience Events z przypomnieniem *(tunable)*.
- **Walka:**
  - co-op dla wszystkich na serwerze, wspólna pula HP skalowana liczbą graczy: `HP = baza · (1 + 0,8 · (n−1))` *(tunable)*;
  - limit 300 s;
  - boss atakuje wszystkich, z czytelnymi ostrzeżeniami;
  - licznik na HUD i mapie, ogłoszenie na serwerze 60 s przed startem.
- **Nagrody** dla każdego, kto zadał ≥ 3% obrażeń albo był aktywny ≥ 30 s:
  - monety, pył, Rare Candy;
  - **1 esencja Nimbulugi.**
  - **3 esencje = Nimbuluga oswojona**, deterministycznie, bez losowania i bez frustracji znanej z GO.

---

## 6. Progresja gracza

### 6.1 Poziomy i XP
- **Poziom gracza:** 1–30 w MVP. XP do następnego poziomu: `round(250 · L^1.6)` *(tunable)*; pierwsze poziomy wpadają szybko.
- **Źródła XP:**

  | Akcja | XP |
  |---|---|
  | Oswojenie | 100 |
  | Nowy gatunek | +500 |
  | Alfa | +300 |
  | Ewolucja | 500 |
  | Pierwsza wygrana ze strażnikiem | 1000 |
  | Boss świata | 300 |
  | Quest dzienny | 150 |

- **Nagrody za poziom:** owocki, mikstury i monety. Poziom podnosi też maksymalny poziom Fluxlingów (§4.2).

### 6.2 Questy (D9)
- **Keeper Hazel prowadzi główną linię:**
  1. wybór startera;
  2. pierwsza więź;
  3. owocek;
  4. kapliczka;
  5. 5 gatunków w indeksie;
  6. Strażnik Łąk;
  7. linia jeziora (3 questy) i Heronmere;
  8. linia wzgórz (3 questy) i Cinderam;
  9. „Chmura nad koloseum”, czyli pierwszy boss świata.
- **Quest poboczny „The Other Two”** (po odznace 2) daje za darmo dwa pozostałe startery. Starter Trio w sklepie jest skrótem, a nie paywallem (§8).
- **Questy dzienne i tygodniowe:**
  - 3 dziennie, np. „oswój 5 typu Water”, „wygraj 3 walki bez obrażeń”, „przejdź 3000 studów z towarzyszem”;
  - 1 tygodniowy większy;
  - nagrody: monety, owocki, pył, Rare Candy.
- **Seria dzienna:** pierwsza więź dnia daje bonus; 7 dni z rzędu daje Golden Honeyberry i Rare Candy.

### 6.3 Waluty (bez waluty premium)
| Waluta | Skąd | Na co |
|---|---|---|
| Monety | questy, walki, bossy, index | owocki, mikstury, kosmetyki za monety |
| Pył | oswojenia, bossy, questy | ulepszenia, drugi ruch |
| Cukierki gatunku | oswojenia, wypuszczanie, towarzysz | ewolucja, ulepszenia |
| Rare Candy | bossy, strażnicy, questy | dowolny gatunek |
| Esencja bossa | boss świata | oswojenie legendy (3 szt.) |

Robuxy kupują produkty wprost (§8). Nie ma „gemów”: research odradza dodatkową warstwę waluty (`research/roblox_market.md` §5.1).

---

## 7. HUD i ekrany

Szczegółowe wireframe'y i mapa wejść: `research/hud_ux.md` §4a. Tu są decyzje.

**Zasada:** kontrolki leżą na krawędziach, środek zostaje czysty, jak w GO. **Pierwszy krok budowy HUD to wizualna makieta do akceptacji właściciela** (§11, M1).

### 7.1 Ekran świata
- **PC:**
  - lewa góra: awatar z pierścieniem XP, poziom, monety i pył, a pod spodem 2 aktywne questy (klik ustawia śledzenie strzałką);
  - prawa góra: minimapa 200×200, chipy wydarzeń (pogoda, licznik bossa, boosty) i pasek **Nearby**;
  - lewa krawędź (tylko PC): Index, Team, Den, Shop, Quests, Map ze skrótami klawiszy;
  - dół na środku: drużyna (3 portrety z pierścieniami HP).
- **Nearby:** 3 najbliższe gatunki, niezłapane najpierw jako sylwetki, z **dokładnym kierunkiem i dystansem**. GO usunął swoje mgliste „ślady”.
- **Nad dzikim stworkiem:**
  - dymek: imię albo „???”, poziom, ikona typu, znaczek NEW dla niezłapanego gatunku, ramka rzadkości;
  - obrys `Highlight` po najechaniu.
- **Telefon:**
  - lewy dół zostaje pusty (gałka ruchu);
  - obok skoku są przyciski FIGHT/Encounter i Map, jeden przycisk MENU na dole pośrodku;
  - górny pasek w jednym rzędzie.
- **Pad:** skróty na D-padzie (góra = mapa, prawo = Nearby, dół = menu). Ikony przycisków pokazuje `InputActionLabel`. Marginesy bezpieczne dla TV, czat wyłączony.

### 7.2 Pozostałe ekrany
Ekran przed walką (§5.1) · HUD walki (HP obu stron, paski energii, przycisk specjalny, portrety do zmiany, licznik czasu) · wynik z oswojeniem · Index z kartą gatunku · karta Fluxlinga (staty, geny, ruchy, Evolve, Power Up) · Team · Den · Bag · Shop · Quests · mapa (M) · cutscenka ewolucji · level-up · intro bossa · lobby i wyniki bossa świata · Settings (m.in. pomijanie powtórzonych animacji).

### 7.3 Mapa (M) i minimapa
- Jeden **wypalony obraz z góry** renderowany z tych samych danych co teren. Kafelki 1024 px (`research/roblox_tech.md` §2).
- **Na mapie:**
  - biomy z zakresami poziomów;
  - zablokowane strefy z wymaganiem („Defeat Mossbruin”);
  - areny z żywymi licznikami;
  - odkryte kapliczki (fast travel kliknięciem);
  - questy, drogi, sklepy, drużyna;
  - prognoza pogody na 4 h z gatunkami, które częściej wychodzą.
- **Nieodkryte miejsca** są przykryte mgłą z ikoną „?”.
- **Klik w biom** otwiera panel habitatów: złapane gatunki w kolorze, reszta jako sylwetki. To spina mapę z indeksem.

### 7.4 Momenty (juice)
- Rytm oswojenia: 3 pulsy i „Bonded!”.
- Nowy gatunek: pełnoekranowe przejście sylwetka → kolor.
- Ewolucja: cutscenka.
- Boss: intro z nazwą.
- **Celebracja rośnie z rzadkością:** Alfa i Shiny mają specjalne dźwięki i ogłoszenie na serwerze (tylko najwyższy tier).
- **Powtórki animacji można pomijać, a nowe gatunki zawsze się pokazują** (wzór Sol's RNG).

### 7.5 Styl
Jasny, pastelowy, zaokrąglone „cukierkowe” panele, mocne kolory typów:

| Typ | Kolor |
|---|---|
| Plant | #3FAE4F |
| Fire | #F06A2A |
| Water | #3F8EE0 |
| Ice | #6FD6F2 |
| Electric | #F5C518 |
| Earth | #B07A3F |
| Wind | #8FD3C9 |
| Metal | #8A94A6 |
| Beast | #C98B5A |
| Spirit | #9B6BE0 |

Fonty (makieta HUD zaakceptowana przez właściciela 2026-09-28 „na razie”, do przejrzenia po pierwszych testach gry):
- **Fredoka One**: nazwy i nagłówki;
- **Nunito** Bold/Black: etykiety;
- **Montserrat** ExtraBold: liczby.

Wszystkie trzy są też w Robloxie. Makieta: https://claude.ai/artifact/E3yVcbG5a8bn3daimyKdLi, źródło w `art/mockups/hud/`. Panele są białe, zaokrąglone (14–20 px), z obrysem 2–3 px i „cukierkowym” cieniem pod spodem. Ikony stworków są renderowane z naszych modeli; ikony interfejsu to proste wektory, bez emoji.

---

## 8. Monetyzacja i zgodność z zasadami

**Zasada: tylko produkty o stałym efekcie** (D13). Ceny to mediany konkurencji z API Robloxa (`research/roblox_market.md` §2.6, §5.1). Ceny pobieramy z Robloxa przez `GetProductInfoAsync`, nigdy na sztywno.

### 8.1 Gamepassy
| R$ | Nazwa | Co daje |
|---:|---|---|
| 99 | **Starter Trio** | Dwa pozostałe startery, stałe geny 10/10/10, bez możliwości wymiany. Proponowany dopiero po pierwszej więzi. Wszystkie da się zdobyć za darmo questem (§6.2). |
| 199 | Remote Storage | Den z każdego miejsca |
| 249 | Tracker | Pokazuje, co żyje w okolicy i gdzie są gniazda. Tylko informacja, bez zmiany szans. |
| 299 | VIP | Kosmetyczna tabliczka i ślad, +10% monet, codzienny stały prezent (np. 5 cukierków). **Bez szczęścia.** |
| 299 | 2× Candy | Na stałe podwaja cukierki z oswojeń i wypuszczania |

### 8.2 Produkty powtarzalne
| R$ | Produkt |
|---:|---|
| 49 | +30 miejsc w Den (do limitu) |
| 49 / 199 / 449 | Paczki cukierków (wybrany gatunek albo Rare Candy) |
| 499 | Season Pass: ścieżka premium, sezon 4–6 tygodni, **tylko deterministyczne nagrody** |
| 899 | Season Pass Deluxe (+10 poziomów) |
| 99 | +5 poziomów sezonu |
| 49–799 | Kosmetyki: stroje trenera, kostiumy Fluxlingów, zestawy |
| jw. | Wersje „[Gift]” każdego produktu (blokada arbitrażu cen regionalnych: `GetUsersPriceLevelsAsync`) |
| 199/mies. | Od 2. miesiąca subskrypcja „Trainer Club”: codzienne cukierki, kosmetyk miesiąca |

### 8.3 Nigdy
- Losowe jajka, skrzynki i spiny.
- Boosty szczęścia, shiny i spawnów.
- Waluta premium dotykająca losowości.
- Fluxlingi za Robuxy silniejsze niż do zdobycia za darmo.
- Wymienialne rzeczy za Robuxy.
- Fluxlingi za Robuxy z losowymi genami.
- Cokolwiek w stylu Pokémonów.
- Fałszywa presja: resetujące się liczniki, „LAST CHANCE”. FTC i badania z 2026 biorą to na celownik.
- Nagrody za oglądanie feedu.
- Napiwki sugerujące nagrodę.

### 8.4 Zgodność od pierwszego dnia
- `PolicyService:GetPolicyInfoForPlayerAsync()` jest podpięte, nawet jeśli nie sprzedajemy niczego losowego.
- **Kwestionariusz dojrzałości:**
  - przemoc: łagodna, stworki znikają przy 0 HP → etykieta Minimal/Mild, dostępna dla wszystkich grup wiekowych;
  - Paid Random Items: No; handel płatnymi rzeczami: No; social hangout: No.
- Brak czatu 1:1 w grze. Przyszły handel (D11) będzie na gotowych frazach z potwierdzeniem obu stron.
- Powiadomienia opt-in tylko dla 13+.
- `ProcessReceipt` jest idempotentny, z historią zakupów w profilu (wzorzec ze Stack SPEC §7.5).

---

## 9. Architektura techniczna

### 9.1 Stos i narzędzia
- **ProfileStore** jest wendorowany w `src/server/Vendor/ProfileStore.luau`: MadStudioRoblox/ProfileStore, commit `45c9847cbcf1fc260369c50eb335aba7c35aecdd` (2025-07-31), Apache-2.0 (licencja w `licenses/`). Aktualizacja = pobranie pliku z nowego SHA i podmiana tego wpisu.
- **Kod:** Luau, **Rojo 7.7** (7.6+ synchronizuje MeshParty), `rokit` (rojo, lune, stylua, luau-lsp), **ProfileStore** do danych.
- **Studio:** wbudowany **serwer MCP** podłączony do Claude Code (`/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP`). Służy do playtestów, zrzutów ekranu, budowania terenu w edycji i odczytu konsoli.
- **Testy:** czyste moduły Luau testowane w **Lune** (`lune run tests`), symulacja ekonomii w Pythonie (`tools/econ_sim.py`), playtesty przez MCP i ręczny test na telefonie przy każdym kamieniu milowym.

### 9.2 Struktura repo
```
fluxlings/
  default.project.json  rokit.toml  SPEC.md  README.md
  src/shared/   Config, Types(TypeChart), Species(dane), Moves, Formulas(stats/power/damage),
                Economy(koszty), Codec(rekordy 36 B), Weather(deterministyczna), Remotes, AssetRegistry(generowany)
  src/server/   PlayerData(ProfileStore), Spawns, Encounters, Battle(ticki 0,5 s), Rewards, Progression,
                Quests, Guardians, WorldBoss, Shop(receipts), Den, Index, AntiCheat
  src/client/   Hud, Minimap, MapScreen, Nearby, EncounterUI, BattleUI, IndexUI, TeamUI, DenUI, ShopUI,
                CreatureRenderer(bones proceduralnie), Camera, Input(IAS), Sfx, Juice
  art/generator/  generator parametryczny Blender (definicje gatunków w Pythonie)
  tools/          blender/export_creature.py, upload_asset.sh (Open Cloud), gen_registry.py,
                  render_map.py, econ_sim.py
  tests/          testy Lune czystych modułów
  research/       raporty researchu (źródła)
```

### 9.3 Dane gracza (ProfileStore)
- `Profile.Data` zawiera:
  - `version`, `trainer {level, xp, coins, dust, rareCandy, badges(bitset), streak, settings}`;
  - `index` (bufor bitsetów: seen / caught / shiny);
  - `candy {speciesId→n}`, `items {berries, potions, moveCrystals, essences}`;
  - `team [3 uid]`, `purchases {receiptId→…}`, `quests {…}`;
  - **`creatures`: `buffer` z rekordami po 36 B** (uid, gatunek, poziom, geny, flagi shiny/alfa/ulubiony, ruchy, HP, data).
- 5000 stworków to ok. 240 KB, przy limicie 4 MB na klucz. Kodowanie odbywa się w `Profile.OnSave`, bez ręcznej kompresji (`research/roblox_tech.md` §7).
- **Błędy kodeka nie mogą zgubić danych:** odczyt przez `pcall` (przy błędzie kick bez nadpisywania zapisu, osobny komunikat dla „nowszej wersji”), zapis w `OnSave` przez `pcall` (przy błędzie zostaje ostatni dobry bufor + głośny `warn`), a każdy stworek przechodzi `Codec.check` już przy dodaniu lub zmianie. Układ bajtów pilnuje „złoty” test; bajty 24–35 przeżywają cofnięcie wersji gry.
- `BindToClose` pisze tylko do tego, czego ProfileStore nie obsługuje (wzorzec ze Stack SPEC §6).

### 9.4 Sieć i spawny
- **Stworki na serwerze to tylko dane.** Serwer losuje spawny i ruch (proste trasy w habitatach).
- **Klient dostaje kompaktowy feed** w `buffer`: ok. 20 B na spawn i ok. 19 B na odcinek ruchu co kilka sekund, czyli ok. 190 B/s dla 40 stworków. Klient sam je renderuje i animuje.
- **Streaming:**
  - `StreamingEnabled`, `ModelStreamingBehavior = Improved`, `StreamOutBehavior = Opportunistic`;
  - `StreamingIntegrityMode = PauseOutsideLoadedArea`, promienie 64/1024, `PredictiveStreamingMode = Enabled`;
  - `MeshStreamingAndImprovedLods = Enabled`, SLIM na statycznych fragmentach świata.

### 9.5 Anty-cheat i RNG
- Całe RNG i cała matematyka (spawny, geny, obrażenia, nagrody) działa na serwerze.
- **Klient wysyła tylko intencje**, walidowane przez serwer:
  - czy gracz jest w zasięgu 40 studów;
  - czy stworek istnieje dla niego;
  - limity częstotliwości: 1 intencja walki na tick, Fast nie częściej niż czas ruchu.
- Nieprawidłowe intencje są ignorowane i logowane.
- Opcjonalnie Server Authority (pełne wydanie 2026-07-09), jeśli ruch/teleport okaże się problemem.

### 9.6 Pipeline modeli
Szczegóły: `research/roblox_tech.md` §3.7.

1. **Generator parametryczny** w Blenderze (`art/generator/`): gatunek = definicja w Pythonie (części metaballi, kolory, akcesoria), jak przy starterach. Shiny to druga paleta.
2. **Rig:** armatura do 12 kości (kręgosłup, głowa, ogon, 4 łapy, uszy), automatyczne wagi.
3. **Eksport FBX** z kolorami wierzchołków: `colors_type='SRGB'`, `add_leaf_bones=False`, `bake_anim=False`, `apply_scale_options='FBX_SCALE_UNITS'`.
4. **Upload przez Open Cloud Assets API** (`assetType: Model`, `model/fbx`) kluczem API właściciela z uprawnieniami „assets” Read + Write. Moderacja „zwykle w ciągu kilku godzin”.
5. **`gen_registry.py`** zapisuje ID do `AssetRegistry.luau`.
6. **W grze:**
   - klient robi `AssetService:CreateMeshPartAsync(...)` raz na gatunek, a potem klonuje;
   - `MeshPart.Color = biały` pokazuje kolory wierzchołków dokładnie, inny kolor działa jako darmowy tint.
7. **Portrety** (PNG 512 px z przezroczystością) renderujemy z tego samego generatora do indeksu i UI. Sylwetka to ten sam PNG z `ImageColor3 = czarny`.
8. **Budżety:**
   - ciało ok. 5000 trójkątów, cały stworek z akcesoriami ≤ 8000 (twardy limit Robloxa to 20 000 na mesh). Koncept Budgolina ma ok. 9,4k przez 12 liści: siatkę liścia trzeba zmniejszyć z 14×7 do ok. 8×5;
   - do 4 wpływów kości na wierzchołek.
9. **Plan awaryjny:** jeśli rig nie przetrwa uploadu przez Open Cloud, import przez Studio 3D Importer (sterowany przez MCP).

### 9.7 Animacja stworków
- **Skinned mesh z proceduralnym `Bone.Transform` po stronie klienta.** Bez uploadu animacji i bez replikacji.
- **Stany:** idle (oddech, ruchy uszu i ogona), chód (kołysanie, praca łap), atak (wypad), trafienie (zgniecenie), omdlenie, radość (oswojenie).
- **Jedna pętla `PreRender`, dławiona odległością:**
  - blisko: pełne 60 Hz;
  - średnio: 20 Hz;
  - daleko: bez kości, tylko przesuwanie.
- Do sprawdzenia w spike'u: `Humanoid` z `EvaluateStateMachine = false` przeciw przebudowom FastCluster.

### 9.8 Świat i mapa
- **Dane świata** (heightmapa, biomy, drogi, habitaty) są jednym źródłem prawdy w repo.
- **Teren** budowany w edycji z tych danych (`Terrain:WriteVoxelChannels`) przez MCP.
- **Propsy:**
  - drzewa, skały i trzciny z generatora w Blenderze (upload jak modele);
  - płotki i mostki przez `ProceduralModel` (bez uploadu).
- **Mapa** renderowana z tych samych danych (`tools/render_map.py`, ortograficzny render w Blenderze), wgrywana jako kafelki 1024 px.
  - Uwaga: upload zwraca ID Decala, nie Image, więc trzeba to sprawdzić w spike'u.
  - Znaczniki, trasy (`Path2D`) i mgłę rysujemy z danych.

### 9.9 Wydajność
Cel: płynnie na tanim Androidzie.

- ≤ 40 widocznych dzikich stworków, animacja kości < 1 ms na klatkę dla 50 stworków (do zmierzenia).
- UI: ≤ 8 aktywnych ViewportFrame'ów. Index używa PNG, nie ViewportFrame'ów.
- MicroProfiler i Network Simulator w Studio przy każdym kamieniu milowym.

### 9.10 Obsługa błędów
- **Profil nie wczytał się albo sesja jest zablokowana:** kick z przyjaznym komunikatem i instrukcją ponownego wejścia.
- **Błąd `CreateMeshPartAsync`:** zastępczy placeholder (sylwetka z prymitywów), ponowienie z backoffem, log.
- **Rozłączenie w walce:** serwer rozlicza to jako ucieczkę; HP drużyny zostaje zapisane.
- **Zakupy:** tylko przez `ProcessReceipt` z idempotencją; nagroda przyznana przed zwróceniem `PurchaseGranted`.
- **Nieprawidłowe intencje:** ignorowane, logowane, licznik podejrzeń na gracza.

---

## 10. Treść pierwszej wersji (MVP)

**Imiona:** przed publikacją każde imię przechodzi szybki test konfliktów (wyszukiwarka, Steam, itch, Roblox). Budgolin, Pandle i Dewbara zostały już sprawdzone. Bubbara odpadła, bo to fanowski pokemon.

### 10.1 Gatunki do oswojenia (21)
| # | Imię | Typ | Rzadkość | Gdzie | Ewolucja | Koncept |
|---|---|---|---|---|---|---|
| 001 | Budgolin | Plant | starter | wybór / quest | → 002 (25) | łuskowiec z liśćmi zamiast łusek, pączek na ogonie |
| 002 | Bloomgolin | Plant | — | ewolucja | → 003 (100) | liście pokrywają grzbiet jak karczoch, pączek rozkwita |
| 003 | Arborgolin | Plant | — | ewolucja | — | wielki opancerzony strażnik lasu, kora na barkach, kwitnąca gałąź |
| 004 | Pandle | Fire | starter | wybór / quest | → 005 (25) | pandka ruda z płomieniem-knotem na głowie, żarzące się paski ogona |
| 005 | Lampanda | Fire | — | ewolucja | → 006 (100) | ogon zawinięty w latarenkę z płomieniem |
| 006 | Pyranda | Fire | — | ewolucja | — | staje na tylnych łapach, płonąca grzywa |
| 007 | Dewbara | Water | starter | wybór / quest | → 008 (25) | kapibara z wielką kroplą wody na głowie |
| 008 | Springbara | Water | — | ewolucja | → 009 (100) | gorące źródełko parujące na grzbiecie |
| 009 | Tidebara | Water | — | ewolucja | — | ogromna spokojna kapibara z wodospadem i wodną grzywą |
| 010 | Thumplet | Beast | Common | łąki | — | króliczek z wielkimi tupiącymi stopami |
| 011 | Woolwisp | Wind | Common | łąki | → 012 (50) | owieczka z runem z chmurki |
| 012 | Nimbleece | Wind | Uncommon | ewolucja | — | burzowy baran z wirującym runem |
| 013 | Buzzbit | Electric | Uncommon | łąki (dzień, słońce/deszcz) | — | pulchny trzmiel ze świecącym paskiem |
| 014 | Plattle | Water | Common | jezioro | — | dziobak z ogonem jak wiosło |
| 015 | Glowisp | Spirit | Uncommon | jezioro (tylko noc) | — | świetlik-duszek |
| 016 | Shardkit | Ice | Rare | oszroniony brzeg (mgła) | → 017 (50) | kryształowy fenek (nasz pierwszy testowy stworek) |
| 017 | Prismfang | Ice | Epic | ewolucja | — | dorosła forma z kryształami na grzbiecie i rogiem |
| 018 | Kindlekid | Fire | Common | wzgórza | → 019 (50) | koziołek z żarzącymi się różkami |
| 019 | Blazehorn | Fire | Uncommon | ewolucja | — | kozica z płonącymi rogami |
| 020 | Rivetle | Metal | Uncommon | wzgórza (jaskinie) | — | okrągły żuk z pancerzem w nity |
| 021 | Nimbuluga | Wind | Legendary | boss świata (3 esencje) | — | podniebny bieługa z chmur |

### 10.2 Strażnicy (nie do oswojenia)
- **Mossbruin** (Plant): olbrzymi niedźwiedź porośnięty mchem.
- **Heronmere** (Water): gigantyczna czapla z wodnymi skrzydłami.
- **Cinderam** (Fire): baran z lawy.

### 10.3 NPC
- **Keeper Hazel** (Mossford): starter, główna linia questów.
- Sprzedawca w sklepie za monety.
- Opiekun Den.
- Zapowiadacz bossa przy koloseum.

---

## 11. Plan wydania

### 11.1 Kamienie milowe
Każdy kamień milowy dostaje osobny szczegółowy plan implementacji (skill writing-plans), zaczynając od M0 + M1. Całość to za dużo na jeden plan.

| M | Zakres | Gotowe, gdy… |
|---|---|---|
| M0 | Fundament: repo, Rojo 7.7, rokit, ProfileStore, szkielet modułów, testy Lune, połączenie MCP ze Studio | pusta gra startuje, dane zapisują się i wczytują, testy przechodzą |
| M1 | **Spike pipeline'u** (Pandle od Blendera przez Open Cloud do animowanego stworka na telefonie) i **makieta HUD** | stworek chodzi i oddycha na telefonie; właściciel akceptuje styl HUD |
| M2 | Startery w grze: 9 modeli linii starterowych, portrety, wybór startera, Den, drużyna, towarzysz | wybierasz startera, a on chodzi za tobą |
| M3 | Świat v1: Mossford i Clover Meadows, spawny, dzień/noc, pogoda | łąki żyją, stworki chodzą i zmieniają się z pogodą |
| M4 | Spotkanie i walka: ekran przed walką, owocki, walka real-time, oswojenie, nagrody | da się oswoić stworka walką na PC, telefonie i padzie |
| M5 | Progresja: XP, ulepszanie, ewolucja z cutscenką, Index, questy (część 1), pełny HUD | pętla z §2.1 działa od początku do końca |
| M6 | Treść: jezioro i wzgórza, 12 dzikich gatunków (010–020 plus Nimbuluga), 3 strażników, boss świata, mapa (M), minimapa, Nearby | cały region jest grywalny |
| M7 | Sklep i zgodność: gamepassy, produkty, receipts, PolicyService, kwestionariusz | zakupy działają w testach i są idempotentne |
| M8 | Szlif: juice, dźwięki, FTUE, wydajność na tanim Androidzie, konsola, playtesty | pierwsze 10 minut działa bez tłumaczenia |

### 11.2 Premiera
- **Zasada 16+:** nowa gra jest najpierw dostępna tylko dla sprawdzonych graczy 16+. Dzieci widzą ją dopiero po **250 zagraniach „mocno zaangażowanych” graczy w 60 dni** albo po zwrotnej ekspresowej weryfikacji za 50 000 R$ (`research/roblox_market.md` §3.2).
- Konto właściciela ma weryfikację wieku i 2FA (potwierdzone 2026-09-26). Opłata za publikację to zwrotne 1000 R$ albo Premium utrzymywane od 2 miesięcy.
- **Plan:**
  1. Soft launch dla 16+ z reklamami Ads Manager w celu „Engagement”.
  2. Obserwacja panelu Audience Reach.
  3. **Kampania na kanałach YouTube dopiero po odblokowaniu młodszych.** Wcześniej widzowie Shortsów nie wejdą do gry, a linki społecznościowe na stronie gry widzą tylko osoby 16+.
- **Update co 1–2 tygodnie:** nowy biom, event, gatunki. Pierwszy duży update to handel (D11) i region 2 ze śnieżnymi szczytami (Ice/Earth).

---

## 12. Ryzyka, spike'i i otwarte pytania

### 12.1 Ryzyka i spike'i
**Do sprawdzenia najpierw** (spike'i w M1; lista z `research/roblox_tech.md` §9):
1. Czy rig przetrwa upload przez Open Cloud?
2. Czy kolory wierzchołków przechodzą w dobrej przestrzeni barw?
3. Czy `CreateMeshPartAsync` skinuje się do odtworzonych kości?
4. Jaki jest koszt animacji kości dla 50 stworków na tanim Androidzie?
5. Czy ID Decala działa w `ImageLabel`?
6. Ile realnie trwa moderacja?

**Pozostałe ryzyka:**

| Ryzyko | Odpowiedź |
|---|---|
| Odczucie walki real-time przez sieć | Ticki 0,5 s, animacja z wyprzedzeniem na kliencie, telegrafowanie ataków; testy w Network Simulator. |
| Zakres | MVP jest celowo małe; wszystko ponad §10 idzie do update'ów. |
| IP | Imiona sprawdzane przed publikacją; nic nie przypomina Pokémonów; łapanie bez kulek (D5, D14). |
| Balans | Wszystkie liczby *(tunable)*; symulacja ekonomii przed M5. |

### 12.2 Otwarte pytania (nie blokują startu)
- Tytuł gry na premierę. Odkrywanie w Robloxie premiuje słowa gatunku, np. „Fluxlings: Catch & Evolve”.
- Godzina sobotniego bossa Giga (propozycja: 18:00 czasu polskiego).
- Lista kosmetyków na premierę.
- Nazwy lokacji (Hearthvale, Mossford, biomy) to propozycje do potwierdzenia.
