# STYL — Quark / Quanta / What Gives? (doodle explainer)

Pomiar: 16 filmow (po 5 najpopularniejszych z kazdego kanalu + 1 Short WG), wrzesien 2026.
Pelne raporty z liczbami, timestampami i dowodami: `raporty/quark.md`, `raporty/quanta.md`, `raporty/whatgives.md`.
Jak z tego zrobic film: `JAK_ROBIC.md`.

| kanal | przyklad | wyswietlenia | czym jest |
|---|---|---|---|
| Quark @quark5050 | What Do Animals Think Of Humans? (vIqTRyX-cq0) | 1.3M | plaskie AI-rysunki ze stickmanem, niebo+trawa, "podmiany" obrazka |
| Quanta @Itzquanta | Do Animals Know They Exist? (qZdeB4MOhPA) | 1.4M | AI-doodle markerem (MS Paint), opalona glowa z wylupiastymi oczami, pokaz slajdow |
| What Gives? @ButWhatGives | Weird Animal Facts P1 (zq4Gd-7MXvE) | 2.0M | recznie rysowana biala tablica, pop-iny co 0.5-0.9 s, animacja cut-out, narrator-stickman |

---

## 1. WSPOLNE DNA (wszystkie 3 kanaly)

1. **Tylko glos.** Zero muzyki, zero SFX, zero ambientu. Przerwy miedzy zdaniami = cyfrowa cisza (-72 dB).
   Jedyny wyjatek: WG wstawia prawdziwy dzwiek zwierzecia, gdy skrypt mowi "ten dzwiek".
2. **Tylko twarde ciecia.** Zero przejsc, zero fade, zero Ken Burns (zmierzone: 0 ruchu kamery w obrazie u Quark i Quanta).
3. **Kazde ciecie / pojawienie sie elementu = poczatek slowa.** 98-100% w oknie 0.25 s, mediana +0.01 s.
   WG: 1 klatke PRZED slowem.
4. **Brak intro, brak outro, brak napisow** (w long-formach). Pierwsze slowo w 0.00 s na pierwszym obrazku. Koniec 0.6-1.2 s po ostatnim slowie.
5. **Jeden pomysl na obraz.** Obraz zmienia sie w momencie, gdy narrator nazywa nowy rzeczownik, liczbe, instytucje, kontrast.
6. **Tekst na ekranie powtarza slowo-klucz** dokladnie wtedy, gdy pada w narracji. Liczby cyframi.
7. **Temat wygrywajacy = relacja zwierze <-> czlowiek / umysl zwierzecia.**
   - Quark: tytuly z "Humans" maja mediane 23K wyswietlen, bez niego 7.2K.
   - Quanta: filmy o jedzeniu maja mediane 9.2K, filmy o relacji i umysle daja wszystkie hity.
   - WG: znane zwierzeta + "Part 1" nowej serii.
8. **Tempo narracji 165-181 wpm**, spokojny meski glos (Quark/Quanta: najpewniej TTS; WG: prawdziwy czlowiek, nie-native).

---

## 2. LICZBY OBOK SIEBIE

| | Quark | Quanta | What Gives? |
|---|---|---|---|
| fps | 24 | 60 (obrazy statyczne, 30 wystarczy) | 30 |
| dlugosc | 6-8 min | 8-8.5 min | 9-13 min |
| slowa | 950-1350 | 1450-1550 | 1500-2300 |
| wpm | 155-181 | 175-181 | 168-192 |
| nowy obraz co | 2.6-3.5 s (17-23/min) | 3.6-4.5 s (13.5-16.5/min) | nowy UKLAD co ~6 s, ale ZMIANA co 0.53-0.9 s |
| slow na obraz | 7-9 | 10-13 | 2-4 na stan |
| podmiany w obrazie | 10-50 na film (9-19% obrazow) | **0** | 640-810 pop-inow na film |
| ruch | zero | zero | sprite'y cut-out 6-16% czasu |
| tlo domyslne | niebo #99C5F0 + trawa #84A26B (horyzont 80%) | biale #FEFEFE (57%) | biale #FFFFFF |
| grubosc kreski @1080p | 5-8 px | 17-20 px glowne, 7-11 detale | narrator 8 px, zwierzeta 4 px |
| tekst | male litery, odreczny | WERSALIKI markerem | etykiety WERSALIKI + czerwona nazwa gatunku + dopiski (w nawiasach) |
| CTA | brak mowionego; czasem czarna karta "like & sub" | brak | "…as always, I love you guys." + serduszka |
| glosnosc | -17..-21 LUFS, LRA 3 | -23 LUFS, LRA 3 | ~-14 LUFS |

---

## 3. QUARK

### Wyglad
- **Plaski rysunek AI**: czarny kontur ~6 px, lekko drzacy, plaskie wypelnienia, ZERO cieniowania, gradientow, faktury. Tla idealnie plaskie.
- **Scena domyslna (40-50% obrazow)**: niebo na gorze ~80% kadru, cienka czarna falista linia horyzontu na **y≈80%**, pas trawy.
  - REF (1.3M): niebo `#99C5F0`, trawa oliwkowa `#84A26B`.
  - Nowsze filmy: niebo `#A6CFF6`, trawa `#93BE78`.
  - Postacie stoja na linii horyzontu. Duzo pustego nieba.
- **Inne tla**: kremowe wnetrze `#F9F3BC` + pas podlogi `#BFA182`; szary chodnik `#A8A9A7`; piasek `#E9D490`; noc `#0D224D`.
- **Karty tekstowe (3-14% obrazow)**: jednolity kolor, 1-3 linie tekstu malymi literami ~90-120 px, czasem gruba czarna zaokraglona ramka 20 px od krawedzi.
  - Kolory kart: cream `#F9F3BC`, sky `#92BDF2`, orange `#EF884D`/`#FB7623`, yellow `#F6D060`, cyan `#19FFFA`, green `#BEEC9E`, pink `#F3AEDD`, red `#E10102`, navy `#0D224D`, black.
  - Na ciemnych kartach tekst bialy.
- **Bohater**:
  - glowa: idealne biale kolo (~20% wysokosci kadru, ~35% wzrostu postaci);
  - twarz: kropki-oczy ~12 px, rozstaw ~55 px; dwie krotkie plaskie kreski brwi (jedna lekko uniesiona = sceptyczne "meh"); krotka plaska kreska ust nisko, lekko poza srodkiem;
  - cialo: patyczkowe; w REF z krotkimi poziomymi stopami, w nowszych filmach niebieska prostokatna koszulka `#3757D8`, bez stop;
  - ~90% twarzy to kamienna, beznamietna mina.
- **Inni ludzie**: ten sam szablon + kolor koszulki / fartuch laboranta / tunika w cetki (jaskiniowiec) / sukienka + wlosy / czapki. Imie nad glowa odrecznie ("Ben").
- **Zwierzeta**: z profilu, plaski kolor gatunku, kropka-oko, kamienna mina. W nowszych: owalne cialo na patyczkowych nogach.

### Montaz
- Statyczne obrazy pelnoekranowe, twarde ciecia. 75% ciec na poczatku zdania/frazy, reszta na slowie-kluczu.
- Otwarcie szybsze (zmiana co ~1.8 s w pierwszej minucie), srodek ~2.2 s, ostatnie 30 s ~3 s.
- **Podmiany ("reveal") w 15-20% obrazow**, zawsze 1 klatka, na slowie:
  - wskakuje dymek mysli;
  - zmienia sie tekst w dymku (kolejne pytania);
  - lista rosnie punkt po punkcie, a rekwizyt postaci sie zmienia;
  - pojawia sie etykieta ze strzalka;
  - **wielki czerwony X** (`#CC0D27`-`#D00A1E`, ~25 px, od rogu do rogu) na slowie "not/isn't/don't";
  - zmienia sie mina.
- Oryginal robi to edycja AI (caly obraz lekko przerysowany). U nas: nakladki w silniku, wyglada identycznie.

### Stale chwyty
- dymek mysli z mini-rysunkiem / "?" / 2-4 slowami;
- **dymki ze slangiem**, ktorego nie ma w narracji ("yuh man", "i fear greg", "nah your skin just delicious fr") – 9-16 na film;
- odreczna etykieta + zakrzywiona strzalka;
- podzial ekranu kreska;
- scena prezentacji (tablica/wskaznik);
- naukowcy przy stole;
- diagram strzalkowy "A = B";
- parodia popkultury (TED, Mona Lisa, "HUMBLE");
- karta z pytaniem z tytulu w 0:20-0:40;
- ostatnie zdanie na wlasnym obrazie.

### Tekst na obrazach
- 35-42% obrazow, 2-4 slowa.
- W nowszych 95-100% malymi literami, okragly odreczny marker (w silniku: Fuzzy Bubbles).
- Czarny, na ciemnym bialy. Gorna 1/3 kadru albo puste niebo przy obiekcie.
- Dolne 10% puste.

---

## 4. QUANTA

### Wyglad
- **AI-doodle "flamastrem / MS Paint"**:
  - kontury grube, drzace, czarne `#000`: 17-20 px glowne, 7-11 px detale, zaokraglone konce;
  - wypelnienia plaskie, na scenach kolorowych widac pociagniecia markera.
- **Tla (597 obrazow)**:
  - 57% biale `#FEFEFE` (bez widocznych przybrudzen);
  - 23% pelne kolorowe sceny (otwarcie, historie w konkretnym miejscu, powrot na koncu);
  - 13% tonowane: krem `#F6F1D9`, szary `#E1E1E1`;
  - 5% ciemne `#252E30` / noc `#1C2A33`.
  - Zolte tlo tylko w REF.
- **"TY" (40-55% obrazow)**:
  - glowa: duza, plaskie kolo `#D5A16F` z obrysem 18-20 px, ~1/3 wzrostu;
  - oczy: dwa duze biale owale, prawie sie stykaja, grube obrysy; czarne zrenice ~40% oka, czesto zerkaja w bok, oczy lekko rozne = niespokojny, zdziwiony wyraz;
  - reszta twarzy: bez nosa, uszu, wlosow i brwi; usta to jedna krotka kreska;
  - cialo: patyczki tej samej grubosci, bez dloni i stop.
- **Inni ludzie**: ten sam szablon + rekwizyt (fartuch + okragle okulary = naukowiec, zielony kapelusz = straznik, pianka + maska = nurek, chusta = konkretna kobieta).
- **Zwierzeta**: staranniejsze niz ludzie, kreskowkowo-realistyczne, okragle biale "googly" oczy, ludzkie emocje (lzy `#02A0E3`, pot, "?", serca). Czarne sylwetki = zagrozenie.
- **Akcenty**:
  - czerwony `#D90B24` (✗, WRONG, przekreslenia);
  - zielony `#39BB50` (✓, SAFE, YES);
  - zolty `#F8F229` (swiatlo, gwiazdy);
  - niebieski `#499AC8` (slupki);
  - mozg `#F293B9`.

### Montaz
- **Czysty pokaz slajdow**: 0 podmian, 0 ruchu, 0 przejsc. Kazda zmiana = nowy, przerysowany obraz.
- 13.5-16.5 obrazu/min. Rozklad czasu: 11% <2 s, ~50% 2-4 s, ~30% 4-6 s, ~15% 6-8 s, nic powyzej 9.5 s.
- Tempo rowne od poczatku do konca.
- Historie = 3-8 kolejnych przerysowan tej samej sceny, jedno na kazda akcje. Callback moze uzyc tego samego obrazu ponownie.
- Lista pokazana cala naraz. Mozna najpierw pusta "1.? 2.? 3.?", a pozniej wypelniona.

### Szablony obrazow (udzial)

| szablon | udzial | opis |
|---|---|---|
| karta pojeciowa | 30% | TY + zwierze na bialym |
| naglowek | 15% | haslo WERSALIKAMI u gory ~100 px + rysunek |
| scena-historia | 20% | kolor, rok/miejsce w rogu |
| porownanie | 8% | dwie polowy z kreska, naglowek na polowe, ✓ po jednej stronie i ✗ po drugiej |
| karta badania | 5% | "UNIVERSITY OF X 2012" + naukowiec |
| wykres | 4% | recznie rysowany |
| karta tekstowa | 4% | 1-3 slowa 150-250 px z kropka, np. "NOT PREY."; czarne tlo na dygresje ("ONE MORE THING") |
| os czasu / mapa | 4% | z przerywana trasa |
| zblizenie emocjonalne | 3% | lzy |
| siatka 3-4 paneli | 3% | panele z podpisami |
| rekwizyt-metafora | 4% | waga, tablica, drogowskaz, nagrobki |

### Tekst na obrazach
- 50-65% obrazow ma napis, wersaliki markerem, grubosc = kontur.
- Naglowek u gory 3-12% od krawedzi; podpisy przy obiektach ze strzalkami.
- Maksymalnie 1 slowo w teczy na film ("METACOGNITION").

---

## 5. WHAT GIVES?

### Wyglad
- **Plotno biale `#FFFFFF`**. Zadnej faktury, winiety, logo.
- Kolorowa scena tylko gdy zwierze COS ROBI (plynie, biegnie). Scena = dwa plaskie pasy koloru + czarny horyzont 4 px + rzadkie bazgroly:
  - laka `#AEFEFA` / `#AEFE8E`;
  - staw `#DAFAFE` / `#D2EE82`;
  - morze `#BEF6EE` / `#72DAFE`;
  - pod woda `#7AE6FE` z bialymi babelkami-kolkami;
  - glebina `#162E62`.
- **Narrator**:
  - rozmiar: 530 px wysokosci, glowa ~190 px, kreska 8 px monoline;
  - glowa: kosmyk z 3-4 czarnych kresek na prawej gorze;
  - nogi: waski prostokat (belka w biodrach), stopy = poziome owale;
  - rece: makarony bez lokci;
  - kolor tylko: usta `#FC847C`, krawat `#FA0103`, pot, lzy, serca.
  - Sloty: prawy x≈1440 (gdy zwierze z lewej), srodek x≈960, lewy x≈430. Na ekranie 26-43% czasu.
- **Biblioteka ~20 poz podmienianych w 1 klatce** (stopy zostaja w miejscu):
  1. prezentuje (reka w bok, dlonia do gory) – domyslna;
  2. palec w gore "fun fact";
  3. zadowolony smiech;
  4. powaga: rece skrzyzowane + czerwony krawat;
  5. mind-blown (petla wokol glowy);
  6. nerwowe "well…" (kropla potu + "!");
  7. wzruszenie ramion;
  8. smiech przez lzy;
  9. obrzydzenie;
  10. rece w "V";
  11. krzyk;
  12. mysli ("?");
  13. tabliczka "YOU";
  14. V-sign;
  15. rumieniec;
  16. rekwizyt w ustach;
  17. **pozegnanie: oczy-serduszka + piesc do widza – zawsze ostatnie ujecie**.
- **Naukowiec**: wielkie zolte afro `#FCEC74`, okragle blekitne okulary `#9CE4FC`, fartuch, pomaranczowe buty. Running gag: rosnie mu broda.
- **Zwierzeta**: recznie rysowane (Procreate), kontur 4 px, plaski kolor + jeden miekki cien, poprawne proporcje. Komizm z min i sytuacji.
- **Kolory adnotacji**:

| kolor | hex | do czego |
|---|---|---|
| czerwony | `#FC0404` | najczestszy: etykiety, kolka, X, krawat |
| niebieski | `#087BFA` | strzalki |
| magenta | `#FA02F9` | dopiski w nawiasach |
| fiolet | `#8B57FA` | etykiety |
| pomaranczowy | `#FC7102` | etykiety, strzalki |
| cyjan | `#15CDDC` | linie odniesienia |
| zielony | `#2DBE2D` | ✓ |

- **Typografia**:
  - etykiety: wersaliki, reczny krój (Patrick Hand SC), 40-65 px;
  - **nazwa gatunku**: czerwony pedzel mieszanymi literami ~90 px POD zwierzeciem (Kalam Bold) – to jest jednoczesnie karta rozdzialu;
  - dopiski "(like this)": zaokraglony sans magenta ~30-40 px (Nunito);
  - notka u gory: 28-36 px.
- **Zdjecia**: prawdziwe foto wklejone prostokatem (bez ramki/cienia) + czerwone kolko + strzalka. Screeny, mapy, stopklatki z popkultury.

### Montaz / animacja
- **Zmiana co 0.53-0.9 s** (47-82 zmian/min), 2-4 slowa na stan. Nowy element wskakuje w 1 klatce, w pelni narysowany, na poczatku slowa (1 klatke wczesniej).
- **Buduj, potem resetuj**: 3-8 elementow narasta na jednym plotnie; nowe zdanie/temat = twarde ciecie do nowego ukladu. Mozna podmienic element w miejscu (etykieta → globus → Antarktyda).
- **Uklad-rownanie**: [obiekt] → strzalka 350-400 px → [etykieta]; warianty A + B, A > B, A ≠ B (czerwony ukosnik), strzalka do 3 etykiet.
- **Negacja**: czerwony X, ukosnik na strzalce, przekreslenie tekstu; seria "Lies" ma stempel LIE/FALSE obrocony -12°.
- **Miganie**: element 4 klatki widoczny / 3 niewidoczny, x5-6 (np. "duch" muszli).
- **Kamera**: statyczna. Zamiast zoomu **punch-cut** (6-16 na film), czyli twarde ciecie do tego samego ukladu przeskalowanego:
  - x1.2-1.35 = wyroznienie;
  - x0.8-0.9 = poszerzenie, zeby wszedl drugi element.
- **Sprite'y cut-out** (6-16% czasu):
  - ruch liniowy, BEZ easingu, stala predkosc: 80-120 px/s powoli, 550-750 px/s bieg/plywanie, trwa 1-4.5 s;
  - cykl 2 rysunkow (pelzanie, skrzydla, ogon) lub 4 (bieg), kazdy trzymany 6 klatek (bieg) / 4-6 (skrzydla) / 9-12 (pelzanie);
  - przechyl ±5-10° liniowo; podskok ±30 px skokowo (2 pozycje), nie sinusem;
  - bez squash/stretch, bez rozmycia, bez cieni;
  - sprite wychodzi z kadru albo ucina go ciecie;
  - podpisy wskakuja W TRAKCIE ruchu.
- **Rzadkie wyjatki**:
  - petla "pompowania": sprite skacze skokowo o ±50-75 px co 10 klatek (delfiny);
  - jeden zoom z easingiem jako gag "kurczenia" (x0.64 w 12 klatek);
  - liniowa jazda kamery (-333 px/s) i zapetlone przewijane tlo (-920 px/s) przy gonitwie;
  - obok zdjec wkleja tez krotkie prawdziwe klipy wideo ze stockow.
- Galerie poz narratora z oryginalow: `raporty/pozy/`.
- Short = doslowny wycinek z long-formu (bez nowego hooka), pionowo, napisy CapCut (biale, czarny obrys, brzoskwiniowa poswiata `#F9C7B8`, y≈87%), ~200 wpm.

---

## 6. SKRYPTY — szablony

### Quark (950-1350 slow, ~6 min)

| blok | czas | slowa | tresc |
|---|---|---|---|
| HOOK | 0:00-0:20 | 50-60 | konkretna, znana scena ("Imagine a fly…", "Walk through a forest…", "Cats have a reputation problem.") → 3 szybkie przyklady → paradoks |
| PYTANIE | 0:20-0:40 | 40-60 | "…which raises a weird/interesting/bizarre question." + PYTANIE Z TYTULU doslownie (na ekranie karta) |
| SETUP | | 60-80 | "To understand why, we first need to…" + jedna zasada |
| SEKCJE x5-7 | | 120-150 kazda | otwarcie → mechanizm prostymi slowami → 1 badanie/liczba/nazwisko → przyklad z zycia → sucha puenta |
| TWIST | 75-85% | 100-150 | "But here's the catch / Now, here's the strange part" |
| KONIEC | ostatnie 40 s | 90-120 | "So, <pytanie z tytulu>?" → "That depends on…" → nawiazanie do hooka → jedno refleksyjne, dowcipne zdanie |

- Otwarcia sekcji: "Let's start with…", "Cats are different.", "Now, think about…", "Then there's…", "Consider…".
- Przykladowe puenty: "maybe cats think we are trainable giants", "we are like moving trees that drop food".
- Zasady stylu:
  - zdania 8-12 slow, 20-25% zdan ≤5 slow;
  - trojki, anafory;
  - asekuracja "perhaps/maybe/probably" 5-10 razy;
  - "strange/strangest" 2-7 razy;
  - "we/us" przy temacie ludzie vs zwierzeta, "you" przy zwierzetach domowych.
- Komizm przeniesiony w obrazy (slangowe dymki, doslowne metafory).

### Quanta (~1500 slow, ~8:15)

| blok | czas | slowa | tresc |
|---|---|---|---|
| HOOK | 0:00-0:30 | 70-90 | (a) zywa scena w czasie terazniejszym, 2. osoba ("Right now, somewhere…", "You're having the worst day…", "There's a video…") albo (b) uniwersalna regula/statystyka ("Every night, millions…"). Potem konkret/liczba, "That sounds obvious until you actually think about it.", PYTANIE Z TYTULU, czesto sceptyczne drugie pytanie ("Or did you just need them to?") |
| "Let's start with what X can actually…" | | 100-150 | podstawy + 2-3 liczby |
| DOWOD A | | 200-250 | "In [ROK], researchers at [INSTYTUCJA] ran a study where…" → wynik → puenta w 2 krotkich zdaniach ("That's not X. That's Y.") |
| PIVOT "here's" | 25-38% | | "Now, here's where it gets complicated…" / "But here's the part that matters." → sceptyk: "That's the skeptic's argument. And it's fair. Except…" |
| DOWODY B, C | | 300-400 | kolejne gatunki ("[X] are harder to dismiss." / "And then there are elephants."): nazwane badanie albo historia (imie zwierzecia + czlowieka + miejsce + rok + 2-3 liczby) |
| MECHANIZM | | 150-200 | "So, why would evolution do this?" + aforyzm ("…isn't softness. It's infrastructure.") |
| opcjonalnie DYGRESJA | | | "There's one more piece to this that most people haven't heard." (czarna karta) |
| GRANICA WIEDZY | | 150-200 | "The honest answer is that nobody knows." / "What we do know is this." |
| KONIEC | | 120-180 | powrot do sceny z hooka → krotka historia → ostatnie zdanie 2-8 slow ("Sleep well." / "Maybe that's where it starts.") |

- Zero zartow, zero CTA.
- Na film: 3-7 lat, 3-6 nazwisk/instytucji, 4-12 liczb.

### What Gives? (1500-2300 slow)
- **HOOK (1-2 zdania)**: zaprzecz przekonaniu o ZNANYM zwierzeciu. Wzorce:
  - "Did you know that A and B are the same thing?"
  - "[szok %]… But [animal], they are something else."
  - "Let's say you [absurd]… Well, that is a [animal]."
  - "You may know that [belief]. Well, that's a lie."
  - Bez intro.
- **5-8 zwierzat po 60-120 s**. To jest glowna roznica hit vs flop: flop REF mial 3 zwierzeta po 180 s.
  - Otwarcie: "This guy is a…" / "Talking about [ostatnie slowo], …" (skojarzenie).
  - 6-12 faktow z liczba.
  - Co 25-40 s wtracenie: "I guess." / "Well, …" / "Yep." / "Who are we to judge?" / porownanie z popkultury / analogia z ludzkiego zycia rysowana jako scenka.
  - Zamkniecie refrenem.
- **KONIEC**: zdanie o temacie + stale pozegnanie (ich: "…but as always, I love you guys."). Zadnego "subscribe".

---

## 7. TYTULY I MINIATURY

- **Quark**:
  - tytul: pytanie o relacje z "Humans", 4-7 slow, film ≤400 s;
  - miniatura: u gory 2-4 slowa WERSALIKAMI z zaimkiem ("WHAT DO THEY THINK?"), zolte `#F9D42C` z czarnym obrysem; 3-6 zwierzat po lewej patrzy na samotnego stickmana z okraglymi oczami po prawej + dymek "?";
  - styl miniatury bogatszy niz w filmie.
- **Quanta**:
  - tytul: "Do Animals [know/recognize/remember/feel] [you/humans]…?" albo "Why Wild [Predators] [zachowanie] Humans?";
  - miniatura: 2-5 slow zoltych `#FDEF04` WERSALIKAMI z czarnym obrysem na gornej 1/3, z zaimkami THEY/YOU/US i BEZ nazwy zwierzecia; pod spodem 3-4 zwierzeta z emocjami + opalony "ty".
- **What Gives?**:
  - tytul: "[Weird/Worst/Most Depressing] [Animal …] [You Never Knew / In Animal Kingdom] - Part N". Part 1 kazdej serii to hit, kolejne czesci spadaja 3-10x.
  - miniatura: biale tlo; glowa narratora w lewym gornym rogu (przycieta, ~30% wysokosci, skrajna mina); tytul w 3 kolorach: niebieski przymiotnik, CZERWONE SLOWO-KLUCZ, czarny rzeczownik; 3-5 zwierzat w absurdalnych interakcjach.
  - Flopy: zbyt blyszczaca grafika AI, "#15", nieznane zwierzeta.
- Dla Twoich kanalow obowiazuja Twoje formuly z `~/.claude/CLAUDE.md`. Te wyzej sluza tylko do porownania.

---

## 8. JAK ONI TO ROBIA (produkcja oryginalow)

- **Quark i Quanta**:
  - skrypt z LLM → TTS (glos plaski, bez oddechow, identyczne statystyki przerw) → jeden prompt obrazka na 7-13 slow → pokaz slajdow z cieciami na slowach;
  - obrazy z modelu klasy GPT-image; dowody: literowki "EVOLUTIN", "MEEMORY", "suprisingly", dryf stylu, pies zmienia rase co ujecie, skok kroju pisma;
  - podmiany Quarka to edycje AI "ten sam obraz, dodaj X".
- **What Gives?**:
  - rysunki reczne (Procreate), biblioteka powtarzanych poz;
  - montaz w edytorze z liniowymi klatkami kluczowymi (CapCut/Premiere);
  - wlasny glos. AI tylko w nowszych miniaturach.

---

## 9. PROMPTY DO OBRAZOW (gpt-image-2, ~185 kredytow/obraz)

Zasada: wklej blok STYL doslownie, potem scena. Tekst w obrazie podawaj w cudzyslowie.

### Quark
- **STYL**:
  > Flat 2D hand-drawn doodle cartoon, 16:9, minimalist stick-figure explainer style. Uniform black marker outlines about 6px thick, slightly wobbly, flat solid color fills, no shading, no gradients, no texture, lots of empty space.
- **Scena bazowa**:
  > Background: flat pastel sky blue (#A6CFF6) filling the top 80%, a thin black wavy horizon line, a flat light green grass band (#93BE78) along the bottom 20% with two or three tiny black grass tufts. Left: a stick-figure man with a large perfectly round white head, two small black dot eyes, two short flat eyebrow dashes, a short flat deadpan mouth line, [thin black stick body | a solid royal-blue (#3757D8) rectangular T-shirt torso], thin stick arms and legs, standing on the grass line, about 55% of frame height. Right: a simple side-view cartoon [ANIMAL], flat [COLOR], black dot eye, deadpan. Scene action: [literal visual gag for the line "..."]. [Optional: handwritten lowercase black marker text "[2-6 words]" in the sky with a curved arrow.] No photorealism, no extra text, no border.
- **Karta tekstowa**:
  > Flat solid [#EF884D] background filling the entire 16:9 frame. [Optional: thick black hand-drawn rounded-rectangle frame inset 20px.] Centered handwritten lowercase marker lettering in black, 1-3 lines, about 110px tall: "[TEXT]". Nothing else.
- **Edycja-podmiana** (gdy chcesz robic jak oryginal zamiast nakladki w silniku):
  > Edit this exact image. Keep everything else identical… Add ONLY: [dymek z "…" / kolejny punkt listy / etykieta ze strzalka / wielki czerwony X #D00A1E od rogu do rogu]. Do not redraw, move, restyle or recolor anything.

### Quanta
- **STYL**:
  > simple hand-drawn doodle illustration, thick wobbly black felt-tip marker outlines (bold, uneven pressure, rounded line ends), flat solid colour fills with no gradients, minimal detail, naive MS-Paint / whiteboard-explainer look, one idea, 16:9 full frame. Main character "YOU": stick figure with a large perfectly round head filled flat tan (#D5A16F) with a thick black outline, two big white round eyes with black outlines and solid black pupils (slightly different sizes, glancing sideways), no nose, no ears, no hair, a single short straight line for a mouth, straight black stick body, arms and legs of the same thick line weight, no hands or feet. Animals: friendly cartoon style, thick black outlines, natural flat colours, a few fur strokes, round white googly eyes. Any lettering is hand-written ALL CAPS black marker, perfectly spelled. No photorealism, no 3D, no border, no watermark.
- **Scena kolorowa**: "[STYL] SCENE: {miejsce} full-colour flat background: sky #9CD5E6 with outlined clouds, grass #46BF56 with little grass tufts, water #01A0E7… In the {left} third: YOU {akcja}. In the other third: {zwierze + akcja + emocja}. Optional hand-lettered '{ROK}' in the top-right corner."
- **Naglowek / karta**: "[STYL] Pure white background. At top centre the hand-lettered word "{KEYWORD}" in large black ALL-CAPS marker letters (about 10% of image height). Below: {jeden prosty rysunek}." albo "Centre: "{2-3 WORDS}." in huge black marker capitals".
- **Badanie**: "[STYL] White background, very simple room (a few thin perspective lines, one table). Across the top "{INSTITUTION} {YEAR}" in black ALL-CAPS marker. Below: {eksperyment}. A researcher: same stick template in a white lab coat, round black glasses, clipboard."

### What Gives?
- **Sprite zwierzecia** (potem `narzedzia/wytnij.py`):
  > Single {ANIMAL} in {side view walking left}, children's-book-meets-educational doodle style. Clean uniform black outline (about 4px), semi-realistic correct proportions, flat base colours with one soft airbrush shade on the belly, a few short hatch strokes for fur, small black dot eye with a white highlight. Pure white background, no ground line, no shadow, no text, centred, isolated.
- **Cykl ruchu**: ten sam prompt + "drawing 2 of 2 / frames 1-4 of a run cycle, identical design, scale and colours; only legs/tail change".
- **Tlo**:
  > Wide 16:9 flat cartoon background, no characters. Two flat colour zones separated by a single slightly wavy 4px black horizon line: {pale cyan sky #AEFEFA} and {flat light green grass #AEFE8E}. Sparse black ink doodles: 5-8 small grass tufts, 2-3 simple bushes. Flat colours, no gradients, empty centre.
- **Narrator**: w silniku rysowany wektorowo (`kind: "stick"`, `hair: "tuft"`). Nie generuj.

---

## 13. SKRYPT W STYLU HELIOS — DOMYSLNY dla long-formow od 2026-10-01

Decyzja uzytkownika: wszystkie nowe skrypty long-form (i przerobka zebr) pisane stylem kanalu Helios,
nie szablonem Quanta z §6. Wzorce: Helios „Oczy szeroko zamkniete” (PL) i „The Matrix” (EN).
Pierwszy skrypt w tym stylu: public/zebry/skrypt_pelny.txt (Notion: „SKRYPT — Dlaczego nikt nie udomowil zebry? (styl Helios)”).

FORMA
- Jeden ciagly tekst do czytania. ZERO naglowkow, etykiet (hook/teza/sekcja), kresek „---”. Tylko akapity.
- Reklama Schwarzent wpisana w tekst: po wstepie i na samym koncu, dokladnie:
  „Masz firmę i chcesz być na YouTubie? Schwarzent buduje kanały pod klucz. Dziesięć własnych kanałów, ponad siedemset milionów wyświetleń, zero złotówki na reklamę. Wejdź na schwarzent.com i wypełnij brief.”
- LICZBY CYFRAMI (decyzja uzytkownika 2026-10-02 - latwiej mu czytac): „w 2020 roku”, „10 października 2020”, „83%”, „9 razy”, „26-letni”, „ponad 4000 prób”. Daty, nazwiska, konkretne kwoty. (Zasada „slownie” z ~/.claude/CLAUDE.md dotyczy tylko shortow.)
- Wymowa nazwisk, zrodla, notatki - w zwinietych toggle'ach POD skryptem w Notion, nigdy w srodku.

LUK FILMU
1. Scena-klucz w czasie terazniejszym, opisana jak w kinie: „To jest scena/zdjęcie…, którą prawie wszyscy zapamiętali źle / na które prawie każdy patrzy źle.” Miejsce, rok, detale. Zwrot w tej scenie.
2. „I to jest ta scena, i ona zawiera cały film.” + jedno zdanie, co ona naprawde znaczy.
3. „Powiem ci od razu, dlaczego robię ten film.” Co powtarza internet (konkretne zdania-mity) → „usiadłem i sprawdziłem to po kolei, dokument po dokumencie” → „część to bzdury, pokażę, gdzie się rozpadają” → „a pod nimi leży rzecz, o której nikt nie zrobił ani jednej miniatury, chociaż jest zapisana”.
4. Zasiane haczyki: „Zapamiętaj X. Wróci w tym filmie i będzie znaczył coś innego niż teraz.” (2-3 haczyki, KAZDY musi wrocic).
5. Reklama.
6. „Najpierw kontekst.” → historia rozkladana kawalek po kawalku; po kazdym fakcie komentarz-interpretacja.
7. Mity obalane po kolei („Zacznijmy od pierwszego zdania z internetu…”, „Teraz drugie…”, „ta teoria stoi na trzech nogach”) - uczciwie: co prawda, co bzdura, czego nie wiadomo.
8. „I teraz dochodzimy do rzeczy, dla której zrobiłem ten odcinek.” - ukryta, udokumentowana rzecz (badanie, dokument, archiwum).
9. Przejscie do swiata widza: „I teraz przestanę mówić o…, bo…” - co to znaczy dzis / dla ciebie (bez wymyslania liczb; obserwacje oznaczac jako obserwacje).
10. Powrot do sceny z poczatku z nowym znaczeniem + ostatnie, krotkie zdanie-odwrocenie (np. „Na przedzie szedł koń. A zebry szły za nim, nie za człowiekiem.”).
11. Reklama.

GLOS (zwroty do uzywania)
- do widza na „ty”: „Zatrzymaj się tu na chwilę, bo…”, „Zapamiętaj to.”, „Popatrz na tę konstrukcję”, „I teraz posłuchaj…”, „Powtórzę, bo…”, „Przeczytaj to jeszcze raz”, „Pamiętasz…?”, „Powiem ci uczciwie…”.
- pytanie i natychmiastowa odpowiedz: „Kto mu to dał? Prokurator…”, „Ilu osobom…? Ani jednej.”
- aforyzmy-odwrocenia po faktach: „Bill nie jest w tym domu gościem. Bill jest tam usługą.”, „Nie kawaleria. Zdjęcie kawalerii.”, „Oswojenie zdarza się jednemu zwierzęciu. Udomowienie zdarza się gatunkowi.”
- krotkie zdania-ciosy po dlugich; powtorzenia dla nacisku; „I to jest…”, „Czyli…”.
- wlasne stanowisko narratora wprost („powiem ci wprost, co o tym myślę”), ale fakty oddzielone od opinii; czego nie wiadomo - mowic, ze nie wiadomo.
- NIE wymyslac biografii lektora (osobiste wtracenia tylko takie, jakie da uzytkownik); „sprawdziłem”, „przeczytałem” - ok.
- Tonu kanalu ZOO pilnowac: bez wulgaryzmow i polityki, chyba ze uzytkownik o to poprosi.

DLUGOSC: styl jest gadany - przy tej samej tresci wychodzi ~30-40% dluzej niz Quanta (zebry: 2960 slow ≈ 14 min). Jesli uzytkownik poda limit czasu, ciac fakty poboczne, nie komentarz.
Fakty: jak zawsze research + niezalezny fact-check przed oddaniem; zrodla w toggle'u.
