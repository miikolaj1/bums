# JAK ROBIC — film w stylu Quark / Quanta / What Gives?

Silnik: `~/rysunkowe` (Remotion 4.0.486).
Styl z liczbami: `STYL.md`. Jak zamienic zdanie na obraz: `OBRAZ_Z_TEKSTU.md`. Pelne raporty z pomiarow: `raporty/`.
Dema (wyrenderowane, dzialajace): `out/demo-quark.mp4`, `out/demo-quanta.mp4`, `out/demo-whatgives.mp4`.
Zrodla dem: `public/demo/<styl>/` (skrypt.txt, narracja.wav, slowa.json, timeline.json, obrazki).

---

## 0. GDZIE CO LEZY

    ~/rysunkowe/
      STYL.md  JAK_ROBIC.md          wiedza
      raporty/                       3 raporty (EN) + listy filmow kanalow + miniatury hit/flop
      analiza/                       narzedzia do rozbierania kolejnych kanalow (patrz analiza/README.md)
      narzedzia/
        slowa.py                     narracja -> slowa.json (czasy slow)
        podziel.py                   slowa.json -> szkielet timeline.json (ciecia wg tempa kanalu)
        wytnij.py                    sprite na bialym tle -> PNG z przezroczystoscia
        pobierz.py                   pobiera wygenerowane obrazy/audio z ElevenLabs (master_url) do public/<film>/
      src/engine/                    silnik (typy, tla, stickman, warstwy, kompozycja)
      src/filmy/index.ts             REJESTR filmow (1 linijka = 1 kompozycja)
      public/<film>/                 wszystko danego filmu
      out/                           rendery

---

## 1. TEMAT I TYTUL

- Temat ma dotyczyc **relacji zwierze <-> czlowiek albo umyslu zwierzecia**. To sa wszystkie hity Quark i Quanta.
  - Jedzenie i niszowe gatunki = flop.
  - WG: znane zwierze + seria "Part 1".
- Na Twoje kanaly: formuly tytulow z `~/.claude/CLAUDE.md` (ZOO: kontrinstynktywna prawda).

## 2. SKRYPT

Szablon kanalu z `STYL.md` §6. Budzet slow:

| styl | slowa | czas |
|---|---|---|
| Quark | 950-1350 | ~6 min |
| Quanta | 1450-1550 | ~8:15 |
| WG | 1500-2300 | 5-8 zwierzat po 60-120 s |

- Zapisz do `public/<film>/skrypt.txt`: sam tekst narracji, bez didaskaliow.
- Short (np. ZOO): te same zasady obrazu, skrypt wg Twoich zasad short-form.

## 3. GLOS

- Docelowo ElevenLabs:
  - Quark: spokojny meski US, 165 wpm;
  - Quanta: spokojny dokumentalny, 178 wpm;
  - WG: swobodny, pierwsza osoba.
- Zero muzyki i SFX, pauzy ~0.35-0.45 s, cisza w pauzach.
- Plik: `public/<film>/narracja.wav` (mono 44.1k).
- Na szybki podglad wystarczy glos systemowy: `say -v "Reed (English (US))" -r 178 -f skrypt.txt -o n.aiff` (po polsku `-v Zosia`).

## 4. CZASY SLOW

Nagranie przed tym krokiem: `ffmpeg -i raw.mp3 -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,loudnorm=I=-18:TP=-1.5:LRA=5" -ar 44100 -ac 1 narracja.wav` (pierwsze slowo w 0.00 s, rowna glosnosc).


    python3 narzedzia/slowa.py public/<film>/narracja.wav --skrypt public/<film>/skrypt.txt [--jezyk pl]

- Whisper `base`, BEZ podpowiedzi. Podpowiedz w postaci skryptu wywolala petle halucynacji ("They dream. They dream.").
- Skrypt jest dopasowany do rozpoznanych slow, wiec pisownia pochodzi ze skryptu, a czasy z audio.
- Wypisuje slowa z indeksami.
- Slowa bez pary (po polsku whisper myli ~8%) i poczatki zdan sa dociagane do pierwszego dzwieku po ciszy w nagraniu, wiec ciecia na zdaniach trafiaja co do klatki.

## 5. SZKIELET CIEC

    python3 narzedzia/podziel.py public/<film>/slowa.json --styl quark --audio <film>/narracja.wav > public/<film>/timeline.json

- Programowanie dynamiczne: dlugosc ujecia blisko normy kanalu, granice na koncach zdan/przecinkach, kazde ciecie na poczatku slowa.
- Kazda scena dostaje `"at": "q:<pierwsze 3 slowa>"` i `"note"` z tekstem ujecia.

## 6. OBRAZY — dwie drogi (mozna mieszac)

**A. Pelna scena AI** (jak robia Quark i Quanta), czyli jeden obraz na ujecie:
- prompt = blok STYL z `STYL.md` §9 + opis sceny dla tego fragmentu narracji;
- gpt-image-2 przez ElevenLabs (`creative_generate_image`, 16:9, 1K) kosztuje ~185 kredytow (~0.03 $) za obraz;
- najtaniej: 1 generacja na obraz i jeden flow na caly film;
- pobierz `master_url` do `public/<film>/`;
- w timeline: `{"kind":"image","src":"<film>/scena_07.png"}` (bez x/y/w = caly kadr).

**B. Kompozycja w silniku** (tanio, pelna kontrola, podmiany co do klatki):
- tlo z silnika: `sky`, `color`, `white`, `water`, `meadow`;
- stickman z silnika (`kind:"stick"`), z poza, mina, rekwizytami;
- zwierzeta jako sprite'y AI na bialym tle, wyciete: `python3 narzedzia/wytnij.py raw.png sprite.png`;
- dymki, etykiety, strzalki, X, listy, kolka, przekreslenia z silnika.
- WG robi wlasnie tak (biblioteka rysunkow wielokrotnego uzytku). Raz wygenerowany sprite psa sluzy w wielu filmach.

**Kontrola obrazow AI**: literowki w tekstach (oryginaly je maja, Ty nie musisz), zgodnosc stylu, brak dryfu postaci.

## 7. WARSTWY — format timeline.json

    {
      "style": "quark" | "quanta" | "whatgives",
      "audio": "<film>/narracja.wav",
      "tail": 0.8,                      // sekundy po ostatnim slowie
      "scenes": [ { "at": ..., "bg": {...}, "zoom": {...}, "layers": [ ... ] } ]
    }

**Czas (`at`, `until`, `strikeAt`, `move.at`)**:

| zapis | znaczenie |
|---|---|
| `0` | sekundy |
| `"w:12"` | slowo nr 12 |
| `"q:cats are different"` | pierwsze wystapienie frazy od startu sceny (bez znaczenia wielkosc liter, interpunkcja, myslniki) |
| `"+1.5"` | 1.5 s po starcie sceny |

- Scena konczy sie na starcie nastepnej: twarde ciecie.
- Warstwa bez `at` jest od poczatku sceny. Z `at` wskakuje w 1 klatce (WG: 1 klatke przed slowem).

**Tla (`bg`)**:

| tlo | opis |
|---|---|
| `{"kind":"sky","clouds":2,"road":false,"horizon":860,"sky":"#99C5F0","ground":"#84A26B"}` | Quark: niebo + trawa |
| `{"kind":"color","color":"#F6D060","frame":true}` | karta tekstowa; `frame` = czarna zaokraglona ramka |
| `{"kind":"white","smudge":false}` | Quanta i WG |
| `{"kind":"water","sand":true}` | WG: woda z babelkami |
| `{"kind":"meadow"}` | WG: laka |
| `{"kind":"image","src":"..."}` | tlo z obrazka |

**Warstwy (`kind`)**. Wspolrzedne w 1920x1080, `x,y` = srodek (stickman: `y` = linia stop).

| kind | pola | do czego |
|---|---|---|
| `image` | `src`, `x,y,w` (brak = caly kadr), `flip`, `rotate`, `frames:[...]` + `hold` (cykl rysunkow), `move` | sceny AI, sprite'y, zdjecia |
| `stick` | `x,y,h`, `face`, `pose`, `flip`, `hair`, `hairColor`, `skin`, `shirt`, `labCoat`, `tie`, `mark`, `prop`, `move` | postacie |
| `text` | `text`, `x,y`, `size`, `color`, `font` (`hand`/`caps`/`label`/`name`/`aside`), `align`, `rotate`, `rainbow`, `strikeAt`, `maxWidth` | napisy |
| `bubble` | `x,y,w,h`, `thought`, `tail:[x,y]`, `text`, `src` | dymki mysli / mowy |
| `list` | `x,y`, `size`, `items:[{text, at, strikeAt}]` | lista rosnaca punkt po punkcie (Quark) |
| `arrow` | `from`, `to`, `color`, `width`, `bend`, `dashed`, `double` | strzalki |
| `line` | `from`, `to`, `color`, `width`, `dashed` | linie, trasy, linie odniesienia |
| `ellipse` | `x,y,w,h`, `color`, `width` | odreczne kolko z zakladka (WG) |
| `cross` | bez pol = X przez caly kadr (Quark); z `x,y,w,h` = lokalny | czerwony X |
| `check` | `x,y`, `size` | zielony ✓ |
| `divider` | `x` | kreska dzielaca ekran |
| `panel` | `x,y,w,h`, `fill`, `stroke` | prostokaty: tablica, lodowka, stol, labirynt |
| `particles` | `count`, `area` | babelki |
| `mark` | `mark`: `question` / `exclaim` / `heart` / `idea` / `sweat` / `sun` / `moon`; `x,y`, `size` | znaczki |

- **Kazda warstwa**: `at`, `until`, `blink: {"on":4,"off":3,"times":6}` (miganie WG).
- **Ruch** `move: {"to":[x,y], "dur":2.8, "bob":16, "bobPeriod":0.65, "wiggle":3, "step":true, "ease":"linear"}`
  - WG: liniowo, 550-750 px/s, `step:true`.
- **Kamera** `zoom: {"from":1.3, "to":1.3, "x":960, "y":420}`
  - `from == to` = punch-cut WG;
  - `from != to` + `"ease":"linear"` = rzadki liniowy najazd.
- **Miny**: neutral, happy, sad, surprised, worried, angry, smug, crying, blush, hearts, laugh.
- **Pozy**: stand, point, shrug, wave, think, armsUp, hips, hold, present, finger, crossed.
- **Kolory**: nazwy z palety stylu (`red`, `blue`, `magenta`, `purple`, `orange`, `green`, `pink`, `black`, `cyan`, `gold`) albo hex.

## 8. PRZEPISY NA STYL

**Quark**:
- tlo: `sky` (40-50%), karty `color` z tekstem malymi literami;
- stickman bez koszulki (REF) albo `"shirt":"#3757D8"` (nowsze);
- 7-9 slow na obraz; podmiany (`at` na warstwach) w 15-20% obrazow:
  - dymek na slowie;
  - zmiana tekstu dymka (`until` + nowy dymek);
  - lista rosnaca;
  - `cross` na slowie "not";
- dymki ze slangiem, ktorego nie ma w narracji; ostatnie zdanie na osobnej karcie.

**Quanta**:
- ZERO podmian: kazda zmiana = nowa scena (przerysowanie);
- 10-13 slow na obraz, max 9.4 s;
- 57% `white`, 23% kolorowe sceny AI (otwarcie, historie, koniec), 5% ciemne karty (`color` `#252E30`) na dygresje;
- naglowki WERSALIKAMI (`font:"caps"`) u gory, rok w prawym gornym rogu przy kazdym badaniu, naukowcy `labCoat:true`.

**What Gives?**:
- biale plotno, zmiana co 2-3 slowa (`at` na kazdej warstwie), 3-8 elementow narasta, potem nowa scena;
- narrator `hair:"tuft"`, h=530, sloty x=1440/960/430, poza `present` przy zwierzeciu, podmiana miny na slowach-reakcjach;
- nazwa gatunku `font:"name"`, `color:"red"`, ~90 px POD zwierzeciem; dopiski `font:"aside"`, `color:"magenta"`, w nawiasach; etykiety `font:"label"`;
- ruch sprite'ow: `move` liniowy + `step`; cykl nog `frames` + `hold:6`;
- koniec: `face:"hearts"`, ale wymysl wlasne pozegnanie.

## 9. REJESTR, PODGLAD, RENDER

1. Dopisz w `src/filmy/index.ts` import timeline + slowa i wiersz `{id:'moj-film', timeline, words}`.
2. Podglad: `npm run studio` (Remotion Studio w przegladarce).
3. Render: `npx remotion render moj-film out/moj-film.mp4`. Demo 38 s renderuje sie ~2 min.
   Remotion zostawia w AAC 2048 probek (43 ms) opoznienia na poczatku, wiec glos wchodzi ~1 klatke po cieciu. Po renderze podmien sciezke na oryginal: `ffmpeg -i out/moj-film_raw.mp4 -i public/moj-film/narracja.wav -map 0:v -map 1:a -c:v copy -c:a aac_at -b:a 320k -movflags +faststart out/moj-film.mp4` (sprawdzone: przesuniecie 0 probek).
4. Stop-klatka: `npx remotion still moj-film out/klatka.png --frame=120`.
5. Klatka ze srodka kazdej sceny (przed pelnym renderem, gdy czasy scen sa w sekundach): `node narzedzia/klatki.mjs moj-film <katalog> [skala=0.5]`. 178 scen ~3.5 min. Wynik: `sNNN.jpg` + `sceny.json`; zloz z nich arkusz z tekstem narracji i sprawdz, czy napisy nie nachodza na rysunek i nie wychodza za kadr.

## 10. KONTROLA PRZED ODDANIEM

- [ ] kazde ciecie i pojawienie sie elementu na poczatku slowa (przejrzyj klatki w miejscach `at`)
- [ ] zadnych przejsc, fade, zoomow (poza punch-cut WG)
- [ ] gestosc:

  | styl | norma |
  |---|---|
  | Quark | 17-23 obrazow/min, max 8 s |
  | Quanta | 13.5-16.5/min, max 9.4 s |
  | WG | zmiana co 0.5-0.9 s, max ~8 s bez ruchu |

- [ ] tekst na ekranie = slowo, ktore wlasnie pada; liczby cyframi
- [ ] brak muzyki i SFX; cisza w pauzach; koniec 0.6-1.2 s po ostatnim slowie
- [ ] obrazy AI: literowki, spojnosc postaci, zgodnosc palety
- [ ] odtworz caly render od poczatku do konca, nie tylko pojedyncze klatki

## 11. KOSZTY (ElevenLabs, gpt-image-2 ~185 kredytow/obraz)

| styl | obrazow | kredytow | dolarow |
|---|---|---|---|
| Quark 6.5 min (droga A) | ~150 | ~28k | ~5 |
| Quanta 8 min | ~130 | ~24k | ~4.5 |
| WG (droga B) | 30-60 sprite'ow + 5-10 tel, reszta z silnika | ~10k | ~2 |

Sprite'y zostaja w bibliotece na kolejne filmy.
Gemini-3-pro-image jest 6x drozszy (1218 kredytow), uzywaj tylko do trudnej spojnosci postaci.

## 12. TRYB MIESZANY + ANIMACJE (od filmu o zebrach, decyzja 2026-09-30)

Koszty gpt-image-2 w ElevenLabs (sprawdzone estimate_only):
| ustawienie | kredyty/obraz |
|---|---|
| low 1K | ~34 |
| **low 2K** (2048x1152) | **~42** - domyslne dla teł i prostych ujęć |
| **medium 1K** | **~185** - twarze, dlonie, postacie w centrum, sprite'y do animacji |
| medium 2K / 4K | ~267 / ~606 |
| gemini-3.1-flash-image / gemini-3-pro-image | ~406 / ~1218 |

Parametry podaje sie przez creative_add_flow_node + model_parameters {"aspect_ratio":"16:9","resolution":"2K","quality":"low"}, potem creative_run_flow_nodes.
Test (gepard g109/g111/g128): low 2K trzyma styl, w rozmiarze filmu roznica ledwo widoczna; slabsze detale z bliska (dlonie, drobne twarze).

Zasady wariantu mieszanego (~6-9 tys. kredytow na 10-min film zamiast ~36 tys.):
- ~45 unikalnych scen (anegdoty, miejsca), ~80% low 2K, ~20% medium 1K;
- sprite'y do animacji: arkusze kilku poz na jednym obrazku, medium 1K (czyste krawedzie po wycieciu narzedzia/wytnij.py; tnij arkusz w PRZERWIE miedzy rysunkami, nie na srodku - inaczej wchodzi kawalek sasiedniej pozy);
- wykresy, liczniki, mapy, osie czasu, stopery, strzalki - kodem w silniku (0 kredytow);
- ludziki, naukowcy, krolowie, tla - z biblioteki poprzednich filmow;
- obrazki generuj DOPIERO po nagraniu glosu (lektor pomija fragmenty);
- muzyka: te same podklady (0) albo petla 2-3 min (~15 kredytow/s).

Animacje w silniku (opcjonalne pola, stare filmy bez zmian) - przyklad: public/gepard-ruch/timeline.json, render out/gepard-ruch.mp4:
- `anim: {in: pop|slam|slide|fade|draw, dur, from, ease}` na kazdej warstwie;
- text `count: {from, to, at, dur, decimals}` z "{n}" w tekscie;
- image `frames` + `move` = bieg (nogi pracuja tylko w trakcie ruchu), image `zoom` = najazd tylko na obrazek;
- nowe warstwy `stopwatch` (sweep) i `pulse` (fale);
- `boil` (px) na obrazku lub Timeline.boil = drgajaca kreska.
Uzytkownik: test "zajebisty", ale MNIEJ CHAOTYCZNIE - max 1-2 animowane elementy naraz, bez `slam` z trzesieniem na kazdym slowie, boil 2 zamiast 3, spokojniejsze pop.
- 2026-10-02 po filmie o zebrach: drganie (boil 2 na WSZYSTKICH obrazach) za mocne - "trzesa sie wszystkie postacie", widac tez na plakacie.
  OD TERAZ: `"boil": 1, "boilFull": false` w timeline (pelne obrazy stoja, lekko drgaja tylko sprite'y), plakat (plik z "plakat" w nazwie) silnik wylacza sam.
  Przy okazji render ~3x szybszy (boil to filtr SVG na kazdej klatce; zebry z boil 2 wszedzie = 38 min).
