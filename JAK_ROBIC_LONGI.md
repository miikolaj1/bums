# JAK ROBIĆ LONGI ZOO (wzór: KASZALOT, 02.11.2026)

Źródło prawdy dla longów na kanał ZOO. **Aktualny wzór: `~/longi/niedzwiedz/`** (03.11.2026, 11:59, 119 scen, format rundy + tabela;
plan_scen.json, ZASADY_SCEN.md, src_archiwum/, silnik `src/silnik/epoka.tsx`). Folder `~/longi/kaszalot/` i `~/longi/out/` zostały
usunięte (media obu filmów skasowane po renderze). Pierwszy zrobiony tak film to był `~/longi/kaszalot/`
(10:17, oddany jako projekt DaVinci). Nowy film robisz tym samym przebiegiem.

## 0. Budżet kredytów ElevenLabs (zasada Mikołaja od 16.11.2026)
**Cel: ok. 5–6 tys. kredytów na cały film.** „orki_ludzie” zużył ok. 5,5 tys. i wyszedł tak samo dobry jak poprzednie
(kaszalot ok. 18 tys., rekin grenlandzki ok. 8,1 tys.). To nie jest twardy limit, ale nie wydawaj, gdy nie trzeba.
- Grafiki: tylko to, czego nie ma w `public/film/` (najpierw przejrzyj SPRITE). Arkusze 3–6 obiektów, 1 wariant, jedna referencja
  (420 kr; dwie referencje = 655, więc drugą opisz słowami). Przed generacją zawsze `estimate_only`.
- Muzyka: 4–5 krótkich utworów po 45 s (675 kr każdy), a resztę zrób z pętli i przenikań (`orki_ludzie/muzyka/petle.py`).
- Miniatura: 1 grafika (420 kr). Poprawki typu „większe”, „w lewo” czy „inny napis” rób w PIL i Remotion za 0 kr
  (`_miniatura_wieksza.py`). Nową grafikę generuj tylko wtedy, gdy trzeba zmienić pozę albo ujęcie.
- Nigdy nie generuj ponownie, żeby „spróbować jeszcze raz”. Najpierw popraw lokalnie (kadrowanie, kluczowanie, przesunięcie).

---

## 1. Jak film wygląda

- **Referencja stylu:** Depth Theory, „Why You'd Never Want To Meet A Sperm Whale” (`fGcgWaswMns`).
  Płaska animacja 2D na ciemnym oceanie, a prawdziwe klipy pojawiają się rzadko, tylko jako dowód.
- **Proporcja:** ok. 85% animacji. W kaszalocie na 83 sceny 9 było klipami, do tego 2 wstawki z dźwiękiem
  i 1 scena z rycinami. Mikołaj: „nie klipy, czasem tylko”.
- **Prawdziwe materiały — CZASEM, ale w każdym filmie (Mikołaj, 27.11.2026):** po orkach, humbaku, grenlandzkim i pseudorce
  zeszło do 0–1 prawdziwego materiału na film i to za mało („dawajmy czasem klipy normalne, nie dużo ale sporadycznie”).
  Cel: **ok. 3–6 na long** (mniej więcej raz na 3–4 min), każdy 3–8 s, reszta zostaje animacją. Gdzie dawać, po kolei:
  1. **Rzadka, udokumentowana sytuacja z tym zwierzęciem, o której mówi skrypt, a istnieje jej zdjęcie lub nagranie.** To ma
     pierwszeństwo, bo działa jak dowód. Przykład z pseudorki: McSweeney 1984 i ryba podana nurkowi, kamera na lince z 2016,
     zdjęcie samca z pętlą liny (2025). Tam powinno było wejść prawdziwe zdjęcie zamiast samej animacji.
  2. **Pierwsze prawdziwe spojrzenie na zwierzę:** jedno nagranie lub zdjęcie po hooku albo w „dlaczego to ważne”, żeby widz zobaczył je naprawdę.
  3. **Archiwum przy aktach historycznych:** wycinek z gazety, stare zdjęcie (zwykle domena publiczna).
  Bez nagrań samego ataku i bez ran czy ofiar. Źródła: Wikimedia Commons (CC, PD), NOAA/USFWS (PD), archiwa PD, a krótkie okna z YT
  (reportaż, nagranie naukowców) jako dowód, z podpisem źródła w kadrze. Zdjęcie robisz klipem jak `calci.mp4`/`oldtom.mp4` (cały kadr na rozmytym
  tle + wolny najazd). Kandydatów wypisujesz już przy skrypcie (krok 1 w §6), a nie dopiero przy montażu.
  **Doprecyzowanie Mikołaja (29.11.2026, rekin tygrysi):** prawdziwe klipy dostaje TYLKO bohater filmu, kilka sztuk, żeby widz zobaczył,
  jak wygląda na żywo („reszta pass”: bez archiwów, gazet, reportaży, innych zwierząt). Bez znaków wodnych, logo i napisów w kadrze,
  bez podpisu źródła na ekranie (źródła idą do opisu). **Nigdy klipów z martwymi zwierzętami** (padlina, martwa przynęta w pysku).
- **Tła:** komponent `Woda` z gradientem oceanu (`plytko | ton | glebia | ciemno | plansza`), promienie światła,
  dryfujące drobinki, powolny najazd kamery. Do tego stary papier w sepii (historia), zielony ekran RTG/skanu
  i ciemna wektorowa mapa świata (`Mapa`, world-atlas).
- **Postacie:** sprite'y z gpt-image-2 na zielonym tle, wycięte (`narzedzia/kluczuj*.py`). Pływają z falującym
  ogonem, nogami i mackami (`Zwierze`), nurek puszcza bąbelki.
- **Napisy (zasada Mikołaja: „clean motion graphics”):** białe, wersalikami, Montserrat 700–800. Wchodzą słowo
  po słowie (uniesienie, rozmycie, rozstrzelenie liter), akcenty są czerwone `#e5484d` albo zielone `#46c37b`,
  czasem z czerwonym podkreśleniem. Nie za dużo naraz, patrz „Oddech” niżej.
- **KAŻDY napis ma swoją małą ilustrację z ruchem** (uwaga Mikołaja do próbki): przekreślenie, ptaszek,
  krzyżyk, licznik, strzałka, pieczątka, wymiar, postać wpływająca w kadr. Sam napis na pustym tle to błąd.
- **Synchronizacja:** każdy element wchodzi na słowo lektora (`k('słowo')`). Liczby z lektora idą licznikiem,
  a obalane fakty dostają przekreślenie albo pieczątkę.
- **ODDECH (Mikołaj + komentarze widzów, 20.11.2026, szczegóły §17):** obraz NIE ucieka razem z końcem zdania. Każdy nowy napis
  i ilustracja wchodzi najpóźniej 1,5 s przed cięciem, czyli nie na ostatnie słowo sceny, tylko wcześniej. Ilustrujemy myśl, a nie
  każde słowo: jedno zdanie to jeden obraz, między wejściami co najmniej ok. 1 s. `rozwiaz.py` trzyma obraz ok. 0,7 s po ostatnim
  słowie (J-cut), a `sprawdz_k.py` wypisuje każde spóźnione wejście jako `ODDECH`.
- **Struktura skryptu** (jak referencja): hook w 2. osobie („Jesteś w wodzie…”), potem dlaczego to ważne
  (rekordy, mit), [REKLAMA], 5–7 aktów faktów, zwrot („potworem byliśmy my”), dziś, a na końcu zamknięcie
  lustrem hooka i pytanie do komentarzy.
- **Dźwięk:** lektor to głosówka Mikołaja nietknięta (tylko gain do −16 LUFS i limiter). Muzyka ElevenLabs Music
  ok. −33 LUFS, osobny utwór na każdą część. Wstawki z prawdziwym dźwiękiem (kliki, coda) wchodzą w ciszę
  między słowami.

## 2. Przebieg (kolejność pracy)

| # | Krok | Kto / czym | Czas |
|---|---|---|---|
| 1 | Skrypt + plan obrazu + zwiad klipów (katalogi YT i free), wszystko w Notion | ja + agenci zwiadu | przed głosówką |
| 2 | Mikołaj nagrywa głosówkę → `~/Documents/klon glosy/<temat>done.mov` | Mikołaj | |
| 3 | Transkrypcja z czasami słów: Whisper `large-v3-turbo`, `--word_timestamps True` (~9 min na 8,5 min audio) | ja | 10 min |
| 4 | Plan scen `<film>/plan_scen.json` pod faktyczny tekst (lektor pomija zdania!) → `narzedzia/rozwiaz.py` | ja | 30 min |
| 5 | Grafiki w ElevenLabs (gpt-image-2, zielone tło, arkusze) → wycinanie | ja | 20 min |
| 6 | Silnik + 2 sceny wzorcowe, potem **6 agentów `remotion-engineer` równolegle**, po ~15 scen każdy | ja + agenci | ~45 min |
| 7 | Pobranie wybranych okien klipów i rycin (1 agent `video-scout-yt`) | agent, równolegle z 6 | ~70 min |
| 8 | Muzyka ElevenLabs (5–6 części) | ja, równolegle | 5 min |
| 9 | Render scen + kontrola siatek + poprawki | ja | ~20 min |
| 10 | `narzedzia/zloz.py` → FCPXML + audio + podgląd, sprawdzenie synchronizacji | ja | 5 min |
| 11 | Miniatura, opis, tagi | ja | 10 min |

Całość od głosówki do projektu DaVinci zajęła ok. 3 h.

## 3. Pliki i komendy

```
~/longi/
  JAK_ROBIC_LONGI.md          ← ten plik
  narzedzia/
    kluczuj.py                 wycięcie postaci z zielonego tła
    kluczuj_arkusz.py          kilka obiektów z jednego arkusza (sortowane wierszami)
    rozwiaz.py                 plan_scen.json + słowa → src/dane/sceny.json, wstawki.json (cięcia w ciszy)
    renderuj.mjs               render scen do out/<film>/sceny/*.mp4 (bundle raz)
    siatka.py                  siatka kontrolna 3 klatek na scenę z mp4
    zloz.py                    FCPXML + lektor_master + muzyka_pod_film + wstawki + DZWIEK_KOMPLET + podgląd
  src/
    silnik/                    WSPÓLNE: Napisy, Kreski, Obiekty (Woda, Obiekt, Klip, Rycina), Postacie, Mapa, czas, Ocean...
    sceny/g0..g6.tsx           sceny BIEŻĄCEGO filmu (rejestr.tsx je skleja)
    dane/                      słowa, sceny, wstawki BIEŻĄCEGO filmu
    Root.tsx                   kompozycje: film, s01..sNN, W-…, miniatura
  public/film/                 sprite'y (wspólne, do ponownego użycia), klipy/, ryciny/, lektor.wav
  <film>/                      np. kaszalot/
    plan_scen.json             sceny (id, od, typ, opis), wstawki, reklama_plik, muzyka
    vo/                        lektor.wav, lektor_16k.wav, lektor_16k.json (whisper), transkrypt.txt
    muzyka/                    A.mp3, B1.mp3…
    reklama/                   plik reklamy
    klipy/                     katalogi zwiadu, POBRANE.md, _zrodla/ (duże! kasować po akceptacji)
    ZASADY_SCEN.md             brief dla agentów scen (wzór do skopiowania)
    davinci/                   ODDANIE: <FILM>_LONG.fcpxml, audio/, <FILM>_podglad.mp4, miniatura, OPIS_I_TAGI.md
    src_archiwum/              kopia src/sceny + src/dane po skończeniu filmu
```

Wszystkie narzędzia biorą film ze zmiennej `PROJEKT` (domyślnie `kaszalot`):
```
cd ~/longi
PROJEKT=<film> python3 narzedzia/rozwiaz.py
PROJEKT=<film> node narzedzia/renderuj.mjs            # wszystkie; albo: … renderuj.mjs s17 s18
PROJEKT=<film> python3 narzedzia/zloz.py
PROJEKT=<film> python3 narzedzia/siatka.py /ścieżka/siatka.jpg s01 s02 s03
```

## 4. Szczegóły kroków

### Transkrypcja i plan
- `ffmpeg … -c:a pcm_s24le vo/lektor.wav`, potem 16 kHz mono do Whispera (w tle, `nohup`).
- Whisper gubi fragmenty (luki >2 s bez słów). Te okna dotranskrybuj osobno i wstaw do `src/dane/slowa.json`.
- **Porównaj z skryptem**: Mikołaj czyta szybciej (1907 słów w 8:35) i pomija zdania (Pinokio, „sperm whale”, CTA).
  Sceny planujesz pod to, co faktycznie powiedział. Pauz na reklamę i wstawki NIE nagrywa, więc tniemy w ciszy.
- `plan_scen.json`: `od` to pierwsza fraza sceny w brzmieniu Whispera (przekręcenia typu „kaszeloty” zostawiasz).
  Średnio scena ~6 s, 80–85 scen na 8,5 min. Opis każdej sceny ma bity z frazami.
- `wstawki`: `REKLAMA` (po frazie hooka, np. „w bardzo złym świetle”), dźwiękowe `W_*` z `plik`, `start`, `dl`, `filtr`.
  Cięcia `rozwiaz.py` sam przesuwa na najcichsze miejsce (RMS).
- Zwykłe cięcia między scenami `rozwiaz.py` stawia z ODDECHEM: najwcześniej `OGON`=0,8 s po ostatnim słowie sceny, a najpóźniej
  `SPOZN`=0,5 s po pierwszym słowie następnej (§17). Wypisuje medianę oddechu, która powinna wyjść ok. 0,7 s.
- **Lektor przekręcił fakt** („3 tony”, „1850”)? Na ekranie NIE pokazuj tej liczby i zgłoś to Mikołajowi.

### Grafiki (ElevenLabs Full, `creative_generate_image`, gpt-image-2)
- Flow: „Long ZOO – test kaszalot” (`Yqq4qdiEDuuQqHQG0Lvt`), możesz go używać dalej.
- Prompt: „Flat 2D illustration … strict side view, facing right … muted desaturated colours, clean simple shapes
  with subtle painted texture, style of a modern educational nature documentary animation. Isolated on a solid
  pure green #00FF00 background. No water, no shadow, no text.”
- Małe obiekty dawaj na **arkusze** (3–6 obiektów, „must not touch”), żeby było taniej. Duże postacie generuj osobno.
- Domyślnie są 4 warianty po ~185 kredytów. Podglądy: `creative_get_generations` (4 id naraz),
  a `creative_get_flow_run_status` od razu daje `content_url` bez podglądu. Linki wygasają po ~2 h, więc pobieraj od razu.
- Wycinanie: `kluczuj.py` / `kluczuj_arkusz.py` → `public/film/`, wymiary dopisz do `SPRITE` w `Obiekty.tsx`.
- Gotowe sprite'y do ponownego użycia: kaszalot, kaszalot_gora, mlody, nurkujacy, paszcza, nurek, rekin, orka,
  kalamarnica, kolosalna, essex, lodz, przetwornia, kuter, autobus, auto, mozg, swieca, beczka, beczka_drewno,
  skrzynia, plastik, nosorozec, rysunek_dziecka.

### Sceny (agenci)
- Najpierw ja: silnik i 2 sceny wzorcowe (`g0.tsx`), potem brief `ZASADY_SCEN.md` (skopiuj z `niedzwiedz/ZASADY_SCEN.md`).
- 6 agentów `remotion-engineer` w tle, każdy pisze TYLKO swój `src/sceny/gN.tsx`. Robią stille, NIE renderują mp4.
- Sceny powracające (RTG, skan, karta „POTWÓR?”, przekrój głowy) jedna grupa eksportuje, a druga importuje.
- Po każdej grupie: `renderuj.mjs` jej scen + `siatka.py` → obejrzyj. Sprawdzaj nachodzenie napisów,
  napisy za krawędzią kadru (np. „KALIFORNIA”) i liczby, których lektor nie mówi (agent dopisał „~3 TONY”).

### Klipy (agent `video-scout-yt`)
- Brief: lista slotów (nazwa pliku → co widać, długość), wybór z katalogów, wyjście 1920x1080 30 fps H.264 CRF 18
  + AAC, 0,5 s zapasu, `POBRANE.md` z licencjami, `_kontrola.jpg`.
- `start` w scenie dobierasz po siatce klatek z klipu. Klip nie może się skończyć przed końcem sceny.

### Muzyka (ElevenLabs Music v2.5)
- `creative_add_flow_node` (node_type `music`, model `eleven_music_v2_5`,
  `model_parameters: {duration_seconds, instrumental: true, lyrics_type: "instrumental"}`), potem `creative_run_flow_nodes`
  z **`generations_count: 1`** (4 warianty to 4x koszt, a i tak nie da się ich odsłuchać).
- **Zawsze `instrumental: true`.** `creative_generate_in_flow` bez parametrów dał `lyrics_type: auto`, czyli ryzyko wokalu.
- Części w kaszalocie: A tajemnica (hook), B1 ciekawość (anatomia, głębia), B2 ciepło (rodzina), O napięcie
  (atak orek, 28 s), C mrok (Essex, wielorybnictwo), D nadzieja (dziś, zamknięcie). Mapa części jest w `plan_scen.json → muzyka`.
- Sprawdź obwiednię RMS co 5 s: końcówki bywają ciche (B2 miał 25 s ciszy, stąd osobne „O”).
- Koszt: ~1100–2400 kredytów za utwór, zależnie od długości. Kaszalot: ~9,4 tys. za muzykę i ~8,5 tys. za grafiki.

### Składanie (`zloz.py`)
- FCPXML 1.9, 1920x1080, 30 fps. Spine: sceny + reklama (z własnym dźwiękiem) + wstawki.
  Lektor to klipy połączone (lane −1) rozcięte w ciszy, muzyka to jeden plik (lane −2), dźwięk wstawek lane −3.
- Lektor −16 LUFS, reklama korekta do −16 LUFS, wstawki −20 LUFS, muzyka −33 LUFS. Na czas reklamy cisza,
  pod wstawkami −10 dB. Do tego zapasowy `DZWIEK_KOMPLET.wav` i `<FILM>_podglad.mp4`.
- **Reklama Schwarzent „kanał pod klucz” — DOMYŚLNA od 06.11.2026:** `~/longi/reklama/REKLAMA_kanal_pod_klucz_uniwersalna_v6b.mp4`
  (35,8 s, 1080p30, AAC 48k, gotowa do wpięcia). Stara długa `REKLAMA_kanal_pod_klucz_v5_30fps.mp4` (103,2 s; oryginał 24 fps
  `REKLAMA_kanal_pod_klucz_anatomia_v5.mp4`) tylko na wyraźną prośbę. Stara wersja 90 s z kaszalota już nie istnieje.
  Obraz i dźwięk sklejone z `~/Movies/andziaks_long/davinci3/media/{video/026_clip,audio/019_wstawka}_SCHWARZENT.*`.
  Ścieżkę wpisujesz w `plan_scen.json → reklama_plik`.
- Kontrola po złożeniu: whisper na 3,5 s miksu tuż za każdym cięciem (czy wchodzi właściwe zdanie)
  i klatki podglądu w trakcie reklamy (czy się rusza).

### Miniatura
- Tło: ElevenLabs gpt-image-2, „scratchboard engraving, white ink on pure black”, wielkie zwierzę + mały człowiek,
  pusta czerń pod tekst, „no text”. Kaszalot: kaszalot z lewej, większy nurek z latarką z prawej, fale dźwięku.
- Tekst i strzałka idą przez Remotion (kompozycja `miniatura`, `src/Miniatura.tsx`): Montserrat 900, biały + czerwony
  `#e3262b`, czerwona strzałka łukiem do bohatera. Polskich znaków nigdy nie generuj w obrazie.
- `npx remotion still miniatura out/x.png --props='{…}'` → JPG 1280x720 q92.
- Nie kopiuj kompozycji cudzej miniatury 1:1 (Mikołaj kazał odwrócić strony).

### Opis i tagi
- Wzór: `niedzwiedz/davinci/OPIS_I_TAGI.md` (kopia też w `~/Movies/longi/niedzwiedz/`). Hook w 2–3 zdaniach, potem ZAWSZE ta linijka reklamy, słowo w słowo
  (Mikołaj, 11.11.2026; bez UTM i bez emoji): `Chcesz własny kanał na YouTube dla firmy? https://schwarzent.com/kanal-pod-klucz (brief zajmuje 15 minut)`.
  Reklama mówi „link w opisie”, więc ta linijka musi być w każdym longu (ZOO i CELEBRYCI).
  Dalej rozdziały (policzone na osi z reklamą), źródła nagrań z `POBRANE.md` i ok. 25 tagów.

## 5. Pułapki (już raz przerobione)

1. ID kompozycji Remotion nie może mieć `_` → wstawki `W_KLIKI` to kompozycje `W-KLIKI` (renderuj.mjs zamienia).
2. Sklejanie podglądu przez `concat -c copy`: inna skala czasu (1/15360 vs 1/90000) sprawia, że reklama przelatuje
   6x szybciej i staje na ostatniej klatce. Kodowanie z `-video_track_timescale 90000` i `yuvj420p` już jest w zloz.py.
3. Nagranie kliku z NOAA miało 98% energii poniżej 200 Hz (buczenie), więc w wstawce kliknięć jest `highpass=f=800` x2.
4. `Strzalka` w silniku: maska musi mieć `maskUnits="userSpaceOnUse"`, inaczej pionowa i pozioma linia znikają (naprawione).
5. Whisper gubi 2–4 s fragmenty, więc trzeba je dotranskrybować osobno.
6. Agenci dopisują liczby, których lektor nie mówi. Sprawdzaj to.
7. Krótkie sceny (<1 s napisu przed cięciem) są OK, jeśli słowo pada tuż przed cięciem. Nie przesuwaj cięć z ręki.
8. Miejsce na dysku: po kaszalocie zostało ~5 GB. `_zrodla/` klipów to ~3 GB, a podgląd ~330 MB.

## 6. Nowy film krok po kroku

1. `mkdir ~/longi/<film>/{vo,muzyka,reklama,klipy}`; skrypt, plan obrazu i zwiad jak dotąd (Notion).
   W planie obrazu od razu 3–6 miejsc na prawdziwe zdjęcie lub nagranie (zasady w §1, „Prawdziwe materiały”) i lista kandydatów w `klipy/KANDYDACI.md`.
   **Skrypt oddajesz ZAWSZE w Notion** (Mikołaj, 23.11.2026: „skrypt to nie na macu tylko do notion mi dajesz zawsze”): strona „Skrypt — <zwierzę>”
   z ikoną emoji, prywatna, na poziomie workspace (wzór: „Skrypt — delfin”). Na górze kursywą wersja, liczba słów, minuty i ścieżka lokalna,
   potem `---` i skrypt. Do tego podstrona „Źródła i fakty — <zwierzę>”. Lokalny `SKRYPT_vN.md` to tylko kopia, w odpowiedzi podajesz link do Notion.
   **Na końcu każdego skryptu w Notion sekcja „WYMOWA”** (Mikołaj, 29.11.2026: „zawsze na końcu zakładka z wymowami miast, nazwisk, może imion, żebym nie musiał wpisywać”):
   tabela Słowo | Czytaj (po polsku, akcent WIELKIMI literami) | Skąd/uwagi — każda obca nazwa miejsca, nazwisko, imię, nazwa łacińska, statku, projektu, skrót. Wymowę sprawdzaj (Forvo/IPA/Wikipedia), nie zgaduj.
2. Po głosówce: wav + 16k + whisper → `src/dane/slowa.json` (jak w niedzwiedziu: luki >1,5 s dotranskrybuj osobno, potem transkrypt zdaniami w `vo/transkrypt.txt`).
3. Poprzedni film (niedzwiedz) jest już zarchiwizowany w `niedzwiedz/src_archiwum/`. Wyczyść `src/sceny/g0..g7.tsx` (puste eksporty
   `SCENY_GN`), zostaw `rejestr.tsx`. Nowy film renderuje się do `out/<film>/sceny/`. Oddanie: `zloz.py --bez-podgladu` (Mikołaj renderuje sam).
4. `plan_scen.json` (sceny + wstawki + `reklama_plik` + `muzyka`) → `PROJEKT=<film> python3 narzedzia/rozwiaz.py`.
5. Grafiki, które nie istnieją → ElevenLabs. Brief `ZASADY_SCEN.md` (z blokiem ODDECH z `ZASADY_SCEN_wzor.md`) + 6 agentów + agent klipów + muzyka.
6. Przed renderem `python3 narzedzia/sprawdz_k.py`: 0 problemów i 0 `ODDECH`. Render, siatki, poprawki → `PROJEKT=<film> python3 narzedzia/zloz.py` → kontrola → miniatura, opis, tagi.
7. Oddanie: folder `<film>/davinci/` + podgląd do `~/Movies/longi/`.

## 7. Lekcje z filmu „niedzwiedz” (03.11.2026)

- Drugi long zrobiony tym przebiegiem: `~/longi/niedzwiedz/` (11:59 z reklamą, 119 scen, 7 agentów g1–g7). Silnik pod format
  „rundy + tabela”: `src/silnik/epoka.tsx` (Krajobraz, Zwierz, KartaZawodnika, Waga, SiatkaWzrostu, Walka, Tabela, KoloLosowania, OsCzasu).
  Tła i sprite'y gpt-image-2 (1280x720) w `public/film/` i `public/film/tla/`.
- **Folder `~/longi/kaszalot` został usunięty przy sprzątaniu dysku.** Wzór scen/silnika kaszalota jest tylko w `src/silnik/` (Woda, Ocean...).
- **Reklama teraz:** `~/longi/reklama/REKLAMA_kanal_pod_klucz_uniwersalna_v6b.mp4` (35,8 s, domyślna od 06.11.2026;
  niedźwiedź wyszedł jeszcze ze starą v5 103,2 s).
- **Dysk:** każdy `remotion still`/`bundle()` kopiuje całe `public/` (z klipami ~1,2 GB) do `$TMPDIR/remotion-webpack-bundle-*` i NIE sprząta.
  7 agentów naraz zapchało dysk (39 GB, skasowane 03.11 za zgodą Mikołaja). `renderuj.mjs` kasuje już swój bundle; agentom każ
  robić stille przez bundle z lekkim `public/` (dowiązania) i kasować bundle po sobie. Po filmie sprawdź `du -sch $TMPDIR/remotion-*`.
- Mikołaj chce oddania jako projekt DaVinci bez renderu całości: `zloz.py --bez-podgladu`. Bez wstawek dźwiękowych `zloz.py` działa
  (poprawione puste sciszanie).
- Krótkie sceny (<2,5 s) łącz z sąsiednimi przed odpaleniem agentów (`|||` w opisie = dalsza część tej samej sceny). Koniec rundy = jedna
  scena WALKA → TABELA (portret wpada na słowo werdyktu).

## 8. Long z KLIPÓW (szablon: `~/longi/szablon_klipowy`; pierwszy film Trump midterms 06.11.2026, projekt skasowany) — inny typ niż ZOO
- **Start nowego filmu:** `mkdir -p ~/<NAZWA>_MONTAZ/{01_RESEARCH,02_DOKUMENTY,03_GLOS,04_MUZYKA,05_GRAFIKI,06_NAPISY,07_SOURCING/{wstawki,broll,broll_akty},08_DAVINCI/audio}`;
  `cp -R ~/longi/szablon_klipowy/narzedzia ~/<NAZWA>_MONTAZ/`; `cp -R ~/longi/szablon_klipowy/silnik ~/<NAZWA>_MONTAZ/05_GRAFIKI/` (node_modules = symlink do ~/longi);
  `sourcing/dl.py` do `07_SOURCING/_skrypty/`. Skrypty biorą katalog z `PROJEKT=~/<NAZWA>_MONTAZ`, montaz.py nazwę plików z `NAZWA=...`.
  `plan.py` to plan Trumpa: przepisz WSTAWKI, UJECIA, wycięcia, reklamę i muzykę pod nowy film (struktura zostaje).
  Wzory dokumentów w `szablon_klipowy/wzor/`: SKRYPT_v2.md (Notion-format), KATALOG_WSTAWEK.md, KATALOG_BROLL.md, FAKTY.md, napisy_pl.txt, OPIS_I_TAGI.md.
- Komentarz newsowy jak Speed: lektor + wstawki z oryginalnym dźwiękiem (żółte pauzy w Notion) + B-roll z newsów, bez stocka.
  Grafiki tylko na liczby/mapy (Remotion `05_GRAFIKI/silnik`: MapaUSA, Polkole, WykresLinii, Paski, Porownanie, OsCzasu, KartaPost, KartaCytat, Plansza, Lista).
- Zwiad: 2 agenty `video-scout-yt` równolegle (wstawki z dokładnymi cytatami + B-roll per akt), katalogi w `07_SOURCING/`.
- Głosówka przychodzi POCIĘTA (bez pauz) → cięcia pod wstawki w najcichszym miejscu między słowami (`rms50ms.json`).
- `narzedzia/plan.py` (ujęcia kotwiczone na frazach Whispera, `@fraza` = czas w grafice) → `montaz.py rozwiaz|grafiki|zloz`.
  Wstawki przycinaj co do słowa (`slowa_wstawek.py`), po złożeniu whisper na 3 s za każdym cięciem.
- **Wstawki po angielsku = polskie napisy (jak Speed), obowiązkowo.** `06_NAPISY/`: whisper large-v3-turbo na przyciętych wstawkach
  (`wstawki.json` z `os_montazu.json`) → `narzedzia/napisy_szkic.py` (kwestie EN z czasami) → ręczne tłumaczenie w `napisy_pl.txt`
  (`## Wid` + `od-do | tekst`, sekundy od początku wstawki; baza: kolumna PL z `KATALOG_WSTAWEK.md`) → `narzedzia/napisy_json.py`
  → `silnik/renderuj_napisy.mjs` (ProRes 4444 z alfą, `N-<id>.mov`, biały Montserrat 700 na pasku 90%). `montaz.py zloz` sam kładzie je na lane 1 nad wstawką i wypala w podglądzie.
- Muzyka ElevenLabs: krótkie utwory 50–120 s (~15 kredytów/s) zapętlane z przenikaniem w `montaz.py`.
- **Lekcje z Vitaly'ego (08.11.2026, projekt `~/VITALY_MONTAZ`, szablon do skopiowania stamtąd):**
  - Whisper na CPU przy równoległym pobieraniu = kilkanaście razy wolniej. Używaj **MLX** (`mlx-community/whisper-large-v3-turbo`
    jest w cache HF; `pip install mlx-whisper` w venv): 18 min głosówki w ~4 min, wstawki w sekundy.
  - `montaz.py znajdz` dopasowuje teraz ciąg znaków bez spacji (Whisper dzieli „9,5” na `9` `,5`, „18-letni” itd.).
  - Ujęcie zaczynające się ≤0,25 s od cięcia pod wstawkę jest dociągane do cięcia (inaczej 3-klatkowy błysk grafiki przed wstawką).
  - Ręczne cięcie lektora: w wstawce `ciecie=<s>` (najciszej potrafi złapać krótkie słowo po pauzie, np. „Za | późno”).
  - Kontrola cięć po złożeniu: MLX na 2,6 s przed i po każdej wstawce z `DZWIEK_KOMPLET.wav`.
  - `narzedzia/przygotuj_wstawki.py`: cięcie co do słowa + pik (22–82% słowa) + rozmycie + biały błysk na kolejnych kawałkach → `wstawki_gotowe/`.
  - Id kompozycji Remotion bez `_` (np. `W16-2`). Nakładki z alfą (podpisy, daty) = `PLAN.nakladki`, lane 2. Źródło (logo + kanał) siedzi w N-*.mov napisów.
  - `pgrep -f "<fraza>"` w pętli czekającej łapie własną komendę — czekaj na PID (`kill -0`).

## 9. Lekcje z filmu „orki” (09.11.2026)
- Trzeci long tym przebiegiem: `~/longi/orki/` (13:55 z reklamą v6b i wstawką, 141 scen, 7 agentów g1–g7, ok. 3 h). Wszystko animacja,
  jedyny prawdziwy materiał to wstawka W_GRINDWAL (spektrogram + głos z hydrofonu WIRC, CC BY). Archiwum: `orki/src_archiwum/`.
- **Whisper MLX** (venv `~/longi/venv_whisper` → `~/longi/venv_whisper/bin/python -m mlx_whisper …`, przeniesiony 14.11 z ASHTON_MONTAZ,
  więc skrypty w `bin/` mają stare shebangi — zawsze `python -m`; model `mlx-community/whisper-large-v3-turbo` z cache HF): 13 min głosówki w ~2 min.
- **Sprite'y w stylu kaszalota:** zrób obraz-referencję (stare sprite'y na #00FF00) → `creative_create_asset_upload` + `finalize`
  na flow → `creative_generate_image` gpt-image-2 z `connect_from` = ten węzeł, prompt „use the reference ONLY as a style reference”.
  Z referencją wariant kosztuje ~420 kredytów (bez ~185). Arkusze 3–6 obiektów działają; gdy dwa obiekty się stykają, tnij ręcznie.
- **Muzyka taniej:** utwory 60–70 s (15 kr/s, ~1 tys. za utwór) zapętlone lokalnie z przenikaniem 3 s na długość części;
  ten sam nastrój dla dwóch części jako kopia pod inną nazwą (`B` i `B2`, bo zloz.py nadpisuje `_m_<nazwa>.wav`).
  Ostatni utwór sklejony tak, żeby jego kulminacja wypadła na koniec filmu.
- Nowe narzędzia: `narzedzia/stille.mjs` (siatka stilli z lekkim public na twardych dowiązaniach, kasuje bundle — agenci TYLKO tym),
  `narzedzia/slowa_sceny.py s02 s03` (słowa sceny z klatkami), `narzedzia/sprawdz_k.py` (czy `k()` nie łapie słowa z sąsiedniej
  sceny: okno ±0,6 s + dopasowanie 5 liter, np. „wątroby”→„Wątroba”, „humbaki”→„humbak”; poprawka `k('słowo', 2)`).
  Wspólne elementy filmu w `src/silnik/orki.tsx` (Przekroj nad/pod wodą, Lawica, ListaKandydatow, KartaPracy, Papier, Wycinek, OrkaGora,
  Siatka, Zegar, FaleDzwieku, Skan, Sawanna) — do ponownego użycia.
- Render scen grupami zaraz po raporcie agenta (`renderuj.mjs`, ~2 min na 20 scen), całość złożona `zloz.py --bez-podgladu`.

## 10. Lekcje z filmu „humbak” (11.11.2026)
- Czwarty long tym przebiegiem: `~/longi/humbak/` (15:07 z reklamą v6b i wstawką, 135 scen, 7 agentów g1–g7). Jedyny prawdziwy
  materiał to wstawka W_SPIEW (spektrogram + pieśń z hydrofonu NOAA/U.S. Navy SanctSound, Maui). Archiwum: `humbak/src_archiwum/`.
  Wspólne elementy w `src/silnik/humbak.tsx` (KartaOsoby, Cytat, RamkaREC, MapkaWstawka, DataNapis, SiecBabli, PyskZNurkiem, Zacisk).
- **Kolejka renderu przez `pgrep -f "node narzedzia/renderuj.mjs"` się zakleszcza:** pętla czekająca ma ten sam napis we własnej
  komendzie, więc `pgrep` znajduje ją samą i czeka w nieskończoność. Nie kolejkuj grup pętlami — puść jeden `renderuj.mjs` ze
  wszystkimi brakującymi scenami.
- **zsh nie rozbija zmiennej na słowa:** `renderuj.mjs $brak` dostaje jedną kompozycję „s19 s20 …” i pada. Użyj tablicy
  `brak+=($s)` i `"${brak[@]}"`.
- **Wstawka bez filtra dźwięku:** `filtr: ''` w planie wywracało `zloz.py` (pusty `-af`). Poprawione w narzędziu: pusty filtr = `anull`.
- **Napis na ostatnim słowie sceny:** gdy liczba pada tuż przed cięciem (s123 „ponad 1/3” 0,5 s przed końcem), daj napis na słowo
  wcześniej i z szybkim `krok`, inaczej nie zdąży się wypisać.
- **Pomyłki lektora** (zła liczba, rok, „samice” zamiast samców) nie idą na ekran: napis pokazuje prawdę albo nic, a pomyłki
  wypisuję w uwagach `OPIS_I_TAGI.md`.

## 11. Lekcje z filmu „rekin grenlandzki” (12.11.2026)
- Piąty long tym przebiegiem: `~/longi/grenlandzki/` (16:37 z reklamą v6b i wstawką, 171 scen, 7 agentów g1–g7, ok. 3 h). Jedyny prawdziwy
  materiał to nagranie NOAA (ROV, domena publiczna): wstawka W_ROV 6 s + dalszy ciąg w s24. Archiwum: `grenlandzki/src_archiwum/`.
  Wspólne elementy w `src/silnik/rekin.tsx` (PodLodem, Latarka, Rzeka, Klepsydra, Predkosciomierz, Manometr, Termometr, KartaWyboru, MotywNapisy).
- **Taniej w ElevenLabs bez straty jakości (Mikołaj prosił):** grafiki `generations_count: 1` (humbak miał 2 warianty po ~420), 7 arkuszy
  zamiast 13 grafik (3–6 obiektów na arkusz, układ „top row … bottom row” → `kluczuj_arkusz.py … 2`), referencja stylu = `humbak/grafiki/styl_ref.png`
  ponownie wgrana. Miniatura bez referencji (185 kr). Muzyka: 6 utworów 45–60 s (5025 kr), 11 części jako pętle/kopie z przesunięciem startu.
  Razem ok. 8,1 tys. kredytów (kaszalot ok. 18 tys.). Bohatera (rekin z boku) generuj osobno przez `creative_add_flow_node` z `aspect_ratio: 2:1`.
- Klipy z NOAA mają pod spodem muzykę (zmienne akordy w widmie) — dźwięku nie bierz; w `klipy/noaa_rov.mp4` jest syntetyczny szum głębiny
  (`anoisesrc` brown + lowpass), a obraz 640x360 dany w ramce na rozmytym tle (inaczej rozmyty po skalowaniu x3).
- Ostatnia część muzyki (D): plik przycięty `-sseof` dokładnie do długości części, żeby naturalne zakończenie utworu wypadło na koniec filmu.
- Lektor czytał wolniej niż zwykle (172 słowa/min, 2738 słów w 15:53) i ciągiem — wstawkę trzeba było dać po zdaniu z pauzą („Tak wygląda naprawdę.”).
- zsh: glob bez dopasowań przerywa CAŁĄ komendę (`rm … $TMPDIR/stille-*` nic nie skasował) — przy sprzątaniu `setopt nullglob`.
- `k()` łapie też słowo w tej samej scenie wcześniej (5 liter: „wyczuje” → „Wyczuwa”); `sprawdz_k.py` tego nie wykrywa — agenci dają `k('…', 2)`.

## 12a. Lekcje z filmu „livyatan” (14.11.2026)
- Szósty long tym przebiegiem: `~/longi/livyatan/` (12:40 lektora + reklama v6b + wstawka 4 s = 13:20, 161 scen, 7 agentów g1–g7).
  Wspólne elementy w `src/silnik/livyatan.tsx` (Pustynia z `zmierzch`, Mgla, Plankton, Czaszka/CzaszkaGora z podświetleniami cech, Ksiazka,
  KartaInternet). Nowe tła wody w `TLA`: `peru | peru_ton | peru_dno` (zielone morze pełne planktonu). Agenci dokładali prymitywy w `src/silnik/lv_gN.tsx`.
- Jedyny prawdziwy materiał: 2 zdjęcia odlewu czaszki z Wikimedia Commons (CC BY-SA) → klip `klipy/calci.mp4` zrobiony ffmpeg-iem
  (zdjęcie w całości na rozmytym tle 4K + zoompan d=1 + xfade, dźwięk = brązowy szum lowpass 320 Hz), wstawka W_CZASZKA 4 s.
  Przycinanie zdjęcia 1,15:1 do 16:9 ucina czaszkę — zawsze „fit” na rozmytym tle.
- Grafiki: 7 arkuszy gpt-image-2 z referencją `humbak/grafiki/styl_ref.png` (1 wariant, ~420 kr) + tło pustyni (185) + miniatura (185), razem ~3,3 tys.
  Ważne obiekty, które pójdą na pół ekranu (czaszka), generuj osobnym arkuszem na 2 wiersze — na arkuszu z 5 obiektami czaszka miała tylko 616 px.
  Dwa obiekty jeden pod drugim (łóżko + walizka) sklejają się w `kluczuj_arkusz.py` (MaxFilter 29) — rozcinaj po pustych wierszach.
- Muzyka: 6 utworów (5×60 s + 75 s, ~5,6 tys. kr). Części dłuższe niż 2× utwór (`zloz.py` robi tylko `-stream_loop 1`) przygotowuję sam jako
  `muzyka/<część>.wav` (pętla `acrossfade=d=3` od offsetu), źródła w `muzyka/zrodla/`. Część z wstawką w środku kończ scenę PO wstawce (inaczej cisza pod zdjęciem).
- `renderuj.mjs` dla wstawek bierze id z podkreślnikiem (`W_CZASZKA`), nie z myślnikiem.
- Miniatura: tekst nachodził na głowę zwierzęcia — tło przesunięte w prawo w PIL (`miniatura_tlo_liv2.png`), Montserrat 98.

## 12. Sprzątanie po filmie (zasada od 14.11.2026)
- Po oddaniu filmu zostaje TYLKO build i wzory: kod (`src_archiwum/`, `narzedzia/`, `silnik/src`, `_plan.py`), `plan_scen.json` / `plan_montazu.json` /
  `os_montazu.json`, skrypty, FAKTY, PLAN_OBRAZU, ZASADY_SCEN, katalogi źródeł (`KATALOG*.md`, `POBRANE.md`, `*.tsv`), prompty grafik/muzyki
  (`generacje.json`, `GENERACJE.md`, `sprite_prompty.tsv`), transkrypty (`vo/transkrypt.txt`, `slowa*.json`), napisy (`napisy_pl.txt`),
  FCPXML, `OPIS_I_TAGI.md` i JEDNA finalna miniatura. Wyjątki-wzory: `humbak/grafiki/styl_ref.png` (referencja stylu sprite'ów)
  i `niedzwiedz/ref/` (arkusze klatek z referencji).
- Do Kosza idzie: klipy, audio (lektor, muzyka, wstawki), rendery (`out/`, `render*/`, `_seg/`), surowe generacje i warianty miniatur,
  `public/film/{klipy,ryciny,lektor.wav,miniatura_*}`, `.cache`/`.remotion` silnika, `subs/`, logi, `$TMPDIR/remotion-*`.
  FCPXML-e po tym nie otworzą się w DaVinci z mediami — to już tylko zapis struktury osi.
- Zostaje biblioteka sprite'ów `public/film/*.png` + `public/film/tla/` (do ponownego użycia, silnik się do nich odwołuje) i reklamy w `reklama/`.
- 14.11.2026 tak posprzątane: niedzwiedz, orki, humbak, grenlandzki oraz ANTARKTYDA/ASHTON/DOHERTY/VITALY_MONTAZ (~21 GB do Kosza).
- **Od 30.11.2026 (Mikołaj: „projekt DaVinci też już można usunąć”) idzie też cały projekt DaVinci:** `davinci/audio/` i FCPXML. W `davinci/` zostaje tylko
  `OPIS_I_TAGI.md` i miniatury jpg. Usuwaj od razu przez `rm`, nie do Kosza, bo Kosz nie zwalnia miejsca (`~/.Trash` jest zablokowany dla terminala).
  Zostają źródłowe mp3 muzyki (`muzyka/**/*.mp3`, ok. 5 MB na film) jako biblioteka do ponownego użycia za 0 kr, a idą tylko pętle wav.
  Zostają też `grafiki/` (czyste tła miniatur, potrzebne do poprawek napisu) i `public/film/miniatura_*`. `~/Movies/CacheClip` (cache Resolve) też można usuwać.
- 30.11.2026 tak posprzątane: polarny, lampart, tygrys, kalmar, rekin_tygrysi, pseudorka, orki_ludzie, mors, delfin, livyatan + `out/`, `public/film/{klipy,ryciny}`,
  CacheClip → ~21,5 GB (`~/longi` z 25 GB na 3,9 GB, wolne na dysku z 9 na 31 GB).
  Skrypt: lista rozszerzeń mediów + wyjątki, najpierw próba na sucho, potem `trash` (nie `rm`).

## 13. Lekcje z filmu „orki_ludzie” (16.11.2026)
- Siódmy long tym przebiegiem: `~/longi/orki_ludzie/` (17:17 lektora + reklama v6b + wstawka 2,5 s = 17:58, 188 scen, 7 agentów g1–g7 + g0 koordynatora).
  Prawdziwy materiał: zdjęcie szkieletu Old Toma (Wikimedia, CC BY-SA 3.0) jako klip z najazdem na szczękę (`klipy/oldtom.mp4`, PIL + ffmpeg,
  wstawka W_SZCZEKA) i kadr z 1912 (domena publiczna) w ramce. Archiwum: `orki_ludzie/src_archiwum/`.
- Wspólne elementy w `src/silnik/ol.tsx`: `Antarktyda` (przekrój: niebo, góry, płyty lodu na linii wody, toń; warstwy wWodzie/przedLodem/pod),
  `GlowaOrki` (spyhop z obróconego sprite'a orki) oraz makiety TikToka: `Telefon`, `EkranTikTok`, `FilmikPokaz`, `LicznikWysw` (demo „kilka TikToków
  na ekranie + najazd na opis + wyświetlenia” w s169–s174, `src/sceny/g0.tsx`). Agenci dołożyli `ol_g1..ol_g7.tsx` (plaża Punta Norte, zatoka Eden, tratwa...).
- Whisper MLX: CLI to `python -m mlx_whisper.cli` (samo `-m mlx_whisper` nie działa); flagi z myślnikami (`--word-timestamps True`).
- ElevenLabs: saldo kredytów nie jest widoczne przez MCP (a Chrome nie jest zalogowany). `estimate_only` dla muzyki pokazał 27,5 kr/s, a realnie
  pobrało 15 kr/s (675 za 45 s). Ten film: 3 arkusze z referencją (3 x 420) + 5 utworów po 45 s (5 x 675) = ok. 4,6 tys. kredytów.
- Sprite `skrzynia` to skrzynia biegów, nie skrzynia ładunkowa — nie używać jako skrzyń na lodzie.
- Nowe sprite'y z arkuszy mają tylko 130–520 px szerokości — nie powiększać więcej niż ~2x.
- Miniatura: referencja = sprite filmu (`public/film/orka.png` na białym tle) + prompt „design follows the reference image exactly”
  → orka 1:1 jak w filmie, 420 kr. Płetwa weszła pod napis: tło przesunięte w PIL o 70 px w dół, nurek wklejony z powrotem
  na swoje miejsce (czarne tło wokół, szwu nie widać). Napis jednym wierszem, Montserrat 100, tx 44.
- Miniatura v2 (na prośbę: „ustawiona jak na wzorze, większa, lekko w lewo”): pozy 3/4 nie da się zrobić PIL-em z profilu
  (płetwa wypada za kadr). Wzór Mikołaja odbity lustrzanie, napis i strzałka zamalowane na czarno → jedyna referencja (420 kr;
  2 referencje = 655). Wygląd orki z filmu opisany słowami (owalna łata za okiem, szare siodło). Napis obok płetwy w 2 wierszach
  („NIE POLUJE” / „NA CIEBIE”, Montserrat 112, `prawo`, `\n` w `bialy` — Miniatura.tsx ma teraz whiteSpace 'pre').
- „Zwierzę większe” bez kredytów: `orki_ludzie/grafiki/_miniatura_wieksza.py <tlo> <skala> <ax> <ay> <out>` — powiększa wokół
  punktu przy pysku (pysk stoi, ciało wychodzi za lewą krawędź), na prawo od pyska zostaje oryginał (nurek bez kopii), lekki unsharp.

## 14. Lekcje z filmu „lampart” (17.11.2026)
- Ósmy long tym przebiegiem: `~/longi/lampart/` (20:07 lektora + reklama v6b + wstawka 6 s = 20:52, 205 scen, 7 agentów g1–g7 + g0 koordynatora).
  Oddany jako FCPXML (`zloz.py --bez-podgladu`) z głosówką bez cięć (tylko rozcięcia w ciszy pod reklamę i wstawkę). Archiwum: `lampart/src_archiwum/`.
- **Kredyty ok. 4,1 tys.** (cel Mikołaja: mniej niż w orki_ludzie): 3 arkusze gpt-image-2 z referencją `humbak/grafiki/styl_ref.png` (3 x 420,
  16 sprite'ów, w tym bohater `lampart_bok` 974 px na arkuszu 2-wierszowym: góra = 1 duża postać, dół = 3 pozy), 4 utwory po 45 s (4 x 675)
  rozpisane na 11 części w `lampart/muzyka/petle.py`, tło miniatury bez referencji (185). Napis miniatury w Remotion (0 kr).
- Wspólne elementy filmu: `src/silnik/lp.tsx` — `Wneka` (podwodna ściana skały ze skalną wnęką, nurkowie z kątownikami; jeden seed = ta sama
  ściana w kilku scenach), `Katownik`, `Czatownik` (lampart pod taflą, nad wodą tylko nozdrza; obrót wokół nozdrzy w zewnętrznym divie, odbicie
  w wewnętrznym Img — inaczej przy `odbicie` sprite ucieka o ~szerokość). Agenci dołożyli `lp_g1…lp_g6.tsx`.
- Wstawka z dźwiękiem bez gotowego klipu: `lampart/narz/zrob_piesn.py` (STFT numpy → spektrogram odsłaniany linią odtwarzania, PIL → ffmpeg z audio)
  → `public/film/klipy/piesn.mp4`. Nagranie: AWI PALAOA, CC BY 4.0 (audioboom „Polar Sounds”); Wikimedia/freesound nie mają lamparta.
- Lektor czytał wolniej (164 słowa/min). Pomyłki lektora na ekranie poprawione („zauważyć”→ważenie, „samice śpiewają”→samce), lista w OPIS_I_TAGI.
- zsh: `du -sch $TMPDIR/remotion-*` z `nullglob` i bez dopasowań liczy BIEŻĄCY katalog — najpierw `ls`, potem `du`.
- Render w tle przez `( … & )` nie daje powiadomienia — puszczaj `renderuj.mjs` przez Bash `run_in_background`. Raz `renderuj.mjs` padł na jednej scenie
  („Timed out … headless browser”, gdy agenci robili stille) — wystarczyło wyrenderować ją jeszcze raz.
- Miniatura v2 (wzór Mikołaja „NOT SMILING AT YOU”, zwierzę z prawej): układ złożony w PIL ze sprite'ów filmu (`lampart/grafiki/_miniatura_uklad_lp.py`:
  odbity `lampart_bok` x4,7 obrócony o 13° wokół nosa, nurek, łuki) → JEDYNA referencja gpt-image-2 „redraw as scratchboard, keep composition
  exactly” → postać 1:1 z filmu i układ jak na wzorze za 420 kr, bez poprawek. Napis „NIE ZOBACZYSZ” / „GO...” (Montserrat 100, `wiersze`).
- Ten układ (zwierzę z prawej) Mikołaj odrzucił: „na wzór naszych” = jak `orki_ludzie/davinci/final.jpg`, czyli zwierzę z lewej, nurek
  z prawej na dole, napis z prawej u góry, strzałka łukiem w dół do nurka. v3: tło v2 odbite w PIL (`_miniatura_uklad_lp_lewo.py`) jako
  referencja, a w prompcie „ONE CHANGE: jaws slightly open, teeth clearly visible” → paszcza z zębami za 420 kr. Napis `prawo`, `bialy` = „NIE ZOBACZYSZ\n”
  (bez `wiersze`, bo spacja po białym spanie przesuwa pierwszy wiersz w lewo), Montserrat 90.
- v4 („nurka jak w orce, lamparta lekko jak na wzorze”): nurek wklejony 1:1 z `miniatura_tlo_ol7.png` (`lampart/grafiki/_wklej_nurka_orki.py`,
  blend „lighter” — białe linie na czerni, bez szwu, 0 kr). Lampart: 2 referencje (kadr v3 bez nurka + wycięta głowa ze wzoru odbita, czerwone
  resztki napisu wyczyszczone) = 655 kr; „nudged slightly toward the second” i tak dało mocne upodobnienie (uśmiech, nos, faktura kropek), kadr został.
  Miniatury tego filmu razem: 185 + 420 + 420 + 655. Lekcja: od razu pytać o układ „jak nasze” (orki/final.jpg), zamiast kopiować układ z wzoru.
- v5 (0 kr): „więcej białych kropek wszędzie, ale mniej niż przy postaciach” → `lampart/grafiki/_kropki.py <tlo> <out> [gestosc]` (9000 pyłków
  + 1100 kropek + 90 gwiazdek, seed 1974, nie na postacie: maska z rozmytej jasności + otoczka 4 px przy jasnych liniach). „Napis lepiej dopasować”
  → Miniatura.tsx ma `rozmiar2` (rozmiar czerwonego): „NIE ZOBACZYSZ” 84 + „GO...” 170, oba do prawej, strzałka spod GO do nurka.
- v6/v7 (0 kr, ostateczna v7): kropki gęstość 0.4; lampart x0,95 i 80 px niżej (`_miniatura_v6.py 80`; 130 było za nisko) z górną krawędzią wtopioną w czerń (60 px), fale = 6 cienkich łuków
  ±36° od nosa, coraz słabsze (`lampart/grafiki/_miniatura_v6.py`). Napis jak „PŁYWA ZA TOBĄ”: jeden wiersz na środku u góry (`srodek` w Miniatura.tsx),
  Montserrat 94, „NIE ZOBACZYSZ” + czerwone „GO...”, strzałka spod GO łukiem do nurka.
- Schemat miniatury od 17.11 (lampart v7, polarny): zwierzę z lewej, pysk ok. 60% szerokości, nurek z orek 1:1 z prawej (`polarny/grafiki/_miniatura.py
  <surowe> <nos_x> <nos_y> <nurek_x> <nurek_y> <out> [kąt fal]` = nurek + 6 łuków od nosa), kropki `lampart/grafiki/_kropki.py ... 0.4`,
  napis jednym wierszem na środku u góry (`srodek`, Montserrat ~100, ostatnie słowo czerwone), strzałka spod czerwonego słowa do nurka.
  Tło: gpt-image-2 bez referencji, 185 kr, prompt „top quarter and right third empty pure black, no people, no text”.
- „Mniej bąbelków, większy, w stronę ekranu” (0 kr): `polarny/grafiki/_mniej_babelkow.py <surowe> <out> <skala> <nos_x> <nos_y> [dy]` — ręczny
  obrys sylwetki (OBRYS, z siatki na surowym tle) wycina bąbelki z czerni (te na futrze zostają), potem powiększenie 1,3 wokół nosa.
  Maska z jasności NIE działa (ciemny dół ciała wypada). Systemowy python nie ma scipy (venv_whisper ma scipy, ale nie ma PIL).
- Polarny v3 („twarz jak na wzorze, łapa widoczna”): 2 referencje (kadr bez bąbelków x1,2 + wycięta i odbita głowa ze wzoru, napis wyczyszczony)
  → twarz warcząca jak na wzorze i cała łapa z pazurami w jednej generacji, 655 kr. Model sam przesunął łapę do kadru, kiedy prompt mówi to wprost.
  Potem tło 20 px w dół (grzbiet pod napisem), nurek + fale `_miniatura.py ... 808 286 1060 300 ... 10`.
- Polarny v4 („bardziej napakowany, lekko”): 1 referencja (surowe v3) + „ONE CHANGE: thicker neck, shoulder hump, heavier forearm”, 420 kr; grzbiet wyżej → tło 30 px w dół, napis 100/ty 16.
- Polarny v5: „umięśniony, nie gruby, ciało jak na wzorze” — v4 (1 ref, „more bulk”) wyszedł GRUBY. Działa: 2 referencje (surowe v3 + całe ciało ze wzoru, odbite) + „lean, athletic, NOT fat/chubby, defined muscles, sinewy forearm” = 655 kr. Słowo „bulk” = tłuszcz, nie używać.
- Polarny v6 (0 kr): fale Z PASZCZY jak w humbaku (`polarny/grafiki/_miniatura2.py <surowe> <paszcza_x> <paszcza_y> <nurek_x> <nurek_y> <out> 85 340 -4`:
  10 łuków ±46°, środek w głębi pyska, wygaszone na futrze maską z jasności). Czarny nurek z latarką wycięty z `humbak/davinci/HUMBAK_miniatura.jpg`
  (kadr 900–1215 x 380–650, czerwona strzałka usunięta z obwódką, czarna sylwetka zasłania fale), stożek światła latarki dorysowany kropkami w stronę paszczy.
- Polarny v7 (0 kr): fale „pod kątem z pyska, subtelniejsze, nie na niego” → `_miniatura2.py surowe_v5 680 385 945 300 out 105 320 16 36 130 50 8` (wachlarz 16°±36° w dół-prawo wzdłuż otwarcia paszczy, 8 łuków jasność 130→50, maska: futro + wielokąt wnętrza pyska + nos, poszerzona 6 px).

## 15. Lekcje z filmu „polarny” (niedźwiedź polarny, 17.11.2026)
- Dziewiąty long tym przebiegiem: `~/longi/polarny/` (17:10 lektora + reklama v6b + wstawka 9,6 s = 17:58, 168 scen, 7 agentów g1–g7 + g0 koordynatora).
  Głosówka przyszła już pocięta (bez luk >1,5 s), Whisper MLX ~3 min. Archiwum: `polarny/src_archiwum/`.
- **Kredyty ok. 3,96 tys.** (bez miniatury): 3 arkusze gpt-image-2 z referencją `humbak/grafiki/styl_ref.png` (3 x 420, 19 sprite'ów: polarny_plywa/skrada/paszcza/mlody/lapa,
  renifer, grizzly, foka_brodata, nerpa_mlode, lis_polarny, edredon, szczeniaki, erin, ayotte, polarnik, dom, pikap, buggy, helikopter) + 4 utwory po 45 s (4 x 675)
  rozpisane na 13 części w `polarny/muzyka/petle.py`. Z biblioteki wzięte: polarny, polarny_atak, polarny_stoi, czaszka_polarny, bieluga, mors, foka, wal_grenlandzki, watroba, serce.
  `estimate_only` w `creative_generate_image` TWORZY węzeł — potem odpal go `creative_run_flow_nodes` (bez drugiego węzła).
- Wspólne elementy: `src/silnik/pb.tsx` — `Zw` (dowolny sprite z SPRITE na gruncie, chód, sylwetka, ciemność), `Miasteczko` (noc w Churchill: domy, latarnie, śnieg, zorza,
  `bloki`, `zamiec`), `Snieg`, `Wiatr`, `Jama` (przekrój zaspy z jamą foki / nora na lądzie, `zaspaY`), `Stacja` + `FlagaPL` (Hornsund), `CienGora` (gradient pod napisy na jasnych tłach).
  Agenci dołożyli `pb_g1…pb_g7.tsx`. `Krajobraz` z epoka.tsx (tła `lod`, `step`) działa z `Zw`.
- Prawdziwe materiały: wstawka W_HORNSUND (film z OneDrive autorów pracy Polar Biology 2021, CC BY 4.0, 59,94 fps → 30, crop 1280x720 x1,5) z głosami polarników
  i **napisami mowy** — Root.tsx ma teraz `napisy: [{od, do, tekst}]` we wstawce (sekundy od startu wstawki, pasek u góry kadru). Klipy USGS z obroży (domena publiczna):
  `usgs_2018.mp4` jest 4:3 z czarnymi pasami → crop 1440x810 od (240,135); pod nim wywiad i muzyka CC BY-NC-SA — dźwięku nie brać. `usgs_lad.mp4` ma angielskie opisy na
  początku każdego ujęcia (3–8 s) — sprawdzaj klatki co 1 s, bo siatka agenta co 2 s myli o ~2 s. Ryciny de Veera (1598, Rijksmuseum CC0) przycięte do ramki ryciny.
- `stille.mjs` nie ma klipów (lekki public) — sceny z `Klip` sprawdzaj renderem `renderuj.mjs`.
- zsh: `siatka.py … $g` z listą w zmiennej → `${=g}` (inaczej jeden argument i ValueError).
- Lektor: „zwykle mu się to udaje” (miało być „nie udaje”) i pominięte CTA z subem — na ekranie bez „udaje”, a w ostatniej scenie karty ŁOPATA/FIRANKA + SUBSKRYBUJ.

## 16. Lekcje z filmu „kalmar” (kałamarnica kolosalna, 18.11.2026)
- Dziesiąty long tym przebiegiem: `~/longi/kalmar/` (18:33 lektora + reklama v6b = 19:12, 205 scen, 7 agentów g1–g7 + g0 koordynatora, BEZ wstawek
  i bez prawdziwych klipów). Oddany jako FCPXML (`zloz.py --bez-podgladu`), bez podglądu i bez miniatury (Mikołaj: „nie renderuj podglądu ani miniaturek”).
  Archiwum: `kalmar/src_archiwum/`. Głosówka z `~/Documents/głosówki/<temat>done.mov` (nie „klon glosy”).
- **Kredyty ok. 3,96 tys.**: 3 arkusze gpt-image-2 z referencją `s4dDMBeZNHRVfjj9vjsA` na flow `2us31wJR9M3xnAcMy9bM` (3 x 420, 17 sprite'ów) + 4 utwory po 45 s (4 x 675)
  rozpisane na 13 części (`kalmar/muzyka/petle.py`). Arkusz „ludzie”: ROV dotykał trawlera — przed `kluczuj_arkusz.py` zamaluj zielenią pas między nimi (PIL).
- Wspólne elementy: `src/silnik/km.tsx` — `MorzeRossa` (Antarktyda bez płyt + mgła + `Statek` z odbiciem w tafli), `Poklad`, `Linia` (longline), `HakKalmara` (obrotowy hak),
  `MozgPrzekroj` (obwarzanek z przełykiem), `Oko`, `Laboratorium`, `Zbiornik` (Te Papa), `MglaPolarna`. Agenci: `km_g1` (AntarNaHaku, KalmarNaRybie), `km_g3`, `km_g5`, `km_g7`.
- **Kierunek sprite'ów:** `kolosalna` i `kalamarnica` mają głowę z LEWEJ (stare sprite'y), nowe patrzą w prawo — wpisz to agentom w brief.
- **Mapa w Merkatorze tnie ląd na 180°** (Morze Rossa, Nowa Zelandia od wschodu): mapka Antarktydy z góry `geoAzimuthalEqualArea().rotate([0, 90])` (g0 s01) albo
  stereograficzna wycentrowana na 180° (g6 `MapaRossa`).
- **Nagrania Schmidt Ocean Institute = „for editorial use only”** (EurekAlert) — nie bierz bez pisemnej zgody (ImageRequests@SchmidtOcean.org); zamiast wstawki animacja ROV.
- **Kolejka renderów znowu się zakleszczyła:** `pgrep -f "…renderuj.mjs s58"` w pętli łapie WŁASNĄ powłokę (ma ten napis w komendzie). Działa tylko:
  `P=<PID z ps>; while kill -0 $P; do sleep 5; done; renderuj.mjs …` — PID odczytaj osobnym `ps -eo pid,command | grep "[n]ode narzedzia/renderuj"`.
  Najprościej: jeden `renderuj.mjs` na wszystkie brakujące sceny naraz (90 scen ≈ 10,6 min).
- Pomyłki lektora: Clarke „20 tysięcy” dziobów (prawda ~10 tys.), strefa „przez 30 lat” (prawda 35) — na ekranie tylko „~5 000 kałamarnic” i „do 2052”, lista w OPIS_I_TAGI.

## 17. Oddech: obraz nie ucieka z końcem zdania (uwaga Mikołaja, 20.11.2026, od filmu „delfin”)
- **Skarga:** klipy i napisy urywają się na końcu zdania. Napis wpada na ostatnie słowo i znika w tej samej chwili, a ludzie tego
  nie lubią. Komentarz widza pod longiem: „czasami trochę męczące są ilustracje i obrazki odzwierciedlające dokładnie słowo po słowie”.
- **Przyczyna (zmierzona na kalmarze):** `rozwiaz.py` ciął 0,25 s przed pierwszym słowem nowej sceny. Przerwa między zdaniami
  u Mikołaja ma medianę 0,22 s, więc obraz znikał praktycznie razem z ostatnim słowem (mediana 0,01 s po nim). `sprawdz_k.py` znalazł
  w kalmarze 173 elementy, które wchodziły w ostatnich 1,5 s sceny, czyli prawie w każdej scenie.
- **Naprawa w narzędziach:**
  - `rozwiaz.py`: `OGON=0.8` (obraz stoi do 0,8 s po ostatnim słowie) i `SPOZN=0.5` (nowa scena wchodzi najpóźniej 0,5 s po swoim
    pierwszym słowie, J-cut). Na danych kalmara mediana oddechu wzrosła z 0,01 s do 0,73 s. `OGON=0` daje stare cięcia bajt w bajt.
    Cięcia pod reklamę i wstawki zostają w ciszy, jak dotąd.
  - Przy J-cut pierwsze słowo sceny pada przed jej startem. `k()` zwraca wtedy 0, więc element jest od pierwszej klatki.
    `slowa_sceny.py` pokazuje wtedy ujemne `@`.
  - `sprawdz_k.py` wypisuje `ODDECH`, gdy element wchodzi później niż 1,5 s przed cięciem. Cel to zero. Wyjątkiem może być tylko
    akcent na istniejącym elemencie (błysk, pulsowanie), nigdy nowy napis.
- **Zasada dla agentów** jest w `ZASADY_SCEN_wzor.md`, w bloku ODDECH. Kopiuj ją do briefu każdego filmu:
  - nowy element wchodzi najpóźniej 1,5 s przed końcem sceny;
  - nic nie schodzi w ostatnich 1,5 s;
  - jedno zdanie to jeden obraz;
  - między wejściami jest co najmniej ok. 1 s.
- **Plan scen:** nie dziel zdania na kilka scen pod kolejne rzeczowniki. Scena trwa całą myśl (zwykle 5–9 s) i ma 2–3 wejścia, a nie
  ilustrację do każdego słowa.
- **Kontrola na podglądzie:** przy każdym cięciu poprzedni obraz musi chwilę „postać” po ostatnim słowie. Jeśli napis mignął, to
  błąd do poprawki przed oddaniem.

## 18. Lekcje z filmu „delfin” (butlonos, 21.11.2026)
- Jedenasty long tym przebiegiem i pierwszy z zasadą ODDECH (§17): `~/longi/delfin/` (15:23 lektora + reklama v6b = 16:01, 153 sceny, 7 agentów g1–g7 + g0
  koordynatora, bez wstawek). Oddany jako FCPXML (`zloz.py --bez-podgladu`), bez podglądu i miniatury. Cięcia z `OGON=0.8`: mediana oddechu 0,76 s.
  `sprawdz_k.py` na całym filmie: 0 problemów, 0 ODDECH. Agenci sami przesuwali wejścia na wcześniejsze słowa (każdy raportował listę).
- **Kredyty ok. 3,96 tys.**: 3 arkusze gpt-image-2 z referencją `s4dDMBeZNHRVfjj9vjsA` (flow `2us31wJR9M3xnAcMy9bM`, 3 x 420, 17 sprite'ów: delfin_bok/paszcza/wyskok/mlody/gora,
  ludzie z plaży, tablica, tacka_ryby, haczyki, hotdog, puszka) + 4 utwory po 45 s (4 x 675) rozpisane na 13 części (`delfin/muzyka/petle.py`).
- Wspólne elementy jasnego filmu: `src/silnik/df.tsx` — `Morze` (słoneczny przekrój: niebo `slonce|pochmurno|zachod|noc`, tafla z falkami, turkusowa toń, `brzeg` z plażą,
  `platforma`), `Zanurz` (część pod wodą przygaszona), `Skok` (delfin wyskakuje łukiem z rozpryskiem), `Pletwa` (płetwa tnąca wodę, nadajnik z sygnałem), `Basen` (delfinarium
  z trybunami), `Rysy`, `Mina`, `TablicaNapis`. Agenci dołożyli `df_g4.tsx` i `df_g7.tsx`; g1 eksportuje `TelefonRejs`, `KadrZaslania`, `PLAZA`.
- Podwodna część plaży w `Morze` była pełnym klinem piasku (agenci zgłosili „ciężki szarozielony klin”) — teraz stok z gradientem, który zanika w toni.
- Whisper MLX przez `nohup` nie wypisuje segmentów do logu aż do końca (bufor) — czekaj na PID (`kill -0`), nie na log. Na końcu dopisał 2× „Dzięki za oglądanie!” — wytnij.
- Dopisywanie do `SPRITE`: szukaj ostatniego wpisu mapy, nie `} as const;` (pierwsze trafienie to `clamp` w Obiekty.tsx).
- Lektor pominął Jamajkę, Teneryfę, Mojácar i Wyspy Owcze, powiedział „Morzu Czarnym” i „Tião ok. 20 lat” — na ekranie poprawione/pominięte, lista w OPIS_I_TAGI.
- Miniatura delfina (2,4 tys. kr — za dużo, następnym razem od razu dopytać o minę): referencja = gotowa miniatura orki
  z zamalowanym napisem i strzałką → układ 1:1 (420). Mina („lekko uśmiechnięty, naturalnie, jak ze zdjęcia”) zajęła
  3 generacje; „lekko otwórz” i „nurek dalej” zrobione lokalnie (`delfin/grafiki/_otworz_pysk.py`, `_przesun_nurka.py`).
  Postać zamiast nurka: realistyczna bez referencji odpadła; z referencją = wycinek nurka (16:9, 420; 1:1 z ref = 562).
  Oddane dwie wersje: `DELFIN_miniatura.jpg` (snorkelista ze stroju filmowego `snorkel_mezczyzna`, narysowany w stylu nurka: ref = nurek + strój opisany słowami, 420) i `DELFIN_miniatura_nurek.jpg`.

## 19. Lekcje z filmu „tygrys” (23.11.2026) — pierwszy long NA LĄDZIE
- Dwunasty long tym przebiegiem: `~/longi/tygrys/` (18:00 lektora + reklama v6b = 18:37, 163 sceny, 7 agentów g1–g7 + g0 koordynatora, bez wstawek). Oddany jako FCPXML
  (`zloz.py --bez-podgladu`), bez podglądu i miniatury. Od głosówki do FCPXML ok. 3 h. `sprawdz_k.py`: 0 problemów, 0 ODDECH. Archiwum: `tygrys/src_archiwum/`.
- **Kredyty 6362** (5490 + test ilustracji 452 + arkusz poprawek 420): 6 malowanych teł lądowych gpt-image-2 BEZ referencji (6 x 185: `dzungla`, `zoo`, `kumaon`, `sundarbany`, `tajga`, `las_suchy` w `public/film/tla/`,
  1280x720, prompt „Wide painted landscape background for a 2D educational nature documentary animation… open middle ground… no animals, no people, no text”; styl zgodny
  ze starymi tłami z niedźwiedzia) + 4 arkusze z referencją `s4dDMBeZNHRVfjj9vjsA` (4 x 420, 22 sprite'y: tygrys_bok/skrada/skok/lezy/amurski/paszcza, chital, gaur,
  corbett, wiesniaczka, zbieracz_miodu, mysliwy_tajga, inspektor, opiekun_zoo, kobieta_kosz, chlopak_bluza, chata_tajga, dom_kamienny, lodka_sundarbany, materac, maska,
  dubeltowka) + 4 utwory po 45 s (4 x 675) na 12 części (`tygrys/muzyka/petle.py`; utwór C miał 5 s ciszy na starcie → `START` w petle.py). Wszystko wyszło za 1. razem.
- **Silnik lądowy `src/silnik/tg.tsx` (do ponownego użycia przy każdym zwierzęciu lądowym):** `Teren` (malowane tło + `pora` dzien|zmierzch|noc|mgla|upal, najazd, kamera,
  śnieg, pyłek, świetliki, `trawa` na 1. planie, warstwy `za`/`przed`), `GRUNT[tlo]` (linia stóp), `Trawa`, `Kladka` (pomost bok/przód z gośćmi), `Slady`, `Oczy`, `PlanszaTg`,
  `Ogrodzenie` (mur z pomiarem / siatka / płotek z tabliczką prądu), `idz`, `lukSkoku`, `FILTR_AMUR`. Postacie na gruncie: `Zw` z `pb.tsx`. Agenci dołożyli `tg_g1…tg_g7.tsx`.
- Tło `step` ma płaty śniegu — na lato (Pekin w lipcu, Kazachstan w lipcu) bierz `pampa`.
- **Whisper turbo gubi tysiące** („3808” → „388”). Gdy liczba w transkrypcie nie pasuje do skryptu, przepisz okno ±3 s pełnym `mlx-community/whisper-large-v3-mlx`
  (jest w cache): potwierdził 3808, a pozostałe różnice (1500 zamiast 1050, „XII wieku”, „z 10 lat”, „702 tygrysy”) były naprawdę w głosówce → na ekranie bez tych liczb, lista w OPIS_I_TAGI.
- Delikatny hook (prawdziwa, świeża śmierć): w briefie osobny blok „DELIKATNE SCENY” — ofiara mała i daleko, atak = błysk + wstrząs + winieta, wspomnienie = świeca + imię + wiek.
  Agenci trzymali się tego bez poprawek.
- Sceny powracające między grupami: daj w briefie DOKŁADNE parametry (seed, kamera, x/y/szer), wtedy obie grupy robią to samo równolegle (POV s124↔s162, Altai na platformie).
- **Poprawka po uwadze Mikołaja („scenki na tłach niskiej jakości, tygrys wisi nad ścieżką”, plansze są OK):**
  - Pełne malowane ilustracje AI całych scen (gpt-image-2, też arkusz 2K 4w1 = 67 kr/scenę) Mikołaj ODRZUCIŁ: „za bardzo AI”. Nie proponować.
  - Działa styl „polarnego”: bohater DUŻY na pierwszym planie (tygrys 700–1300 px, człowiek 330–480 px, stopy y ≈ 960–1040), tło lekko rozmyte (`rozmycie` 1.2–1.6) jako zaplecze,
    nigdy małych postaci w środkowym planie na zboczu (wiszą), zero kloców SVG (ludzie/drzewa/chaty = sprite'y albo `sylwetka` sprite'a), w nocy `ciemnosc` na postaciach.
    Brief: `tygrys/POPRAWKI_SCEN.md` — od następnego filmu na lądzie wpisz te zasady od razu do ZASADY_SCEN.
  - Tłum = ciemne sylwetki prawdziwych sprite'ów (`GOSCIE` w `Kladka`, `TON_SYLWETKI` w tg_g6). Długi mur przez cały kadr (tygrys za nim wyżej), nie wąski słup.
- **Miniatura tygrysa (420 kr, za 1. razem):** referencja = gotowa miniatura polarnego z zamalowanym na czarno napisem, strzałką, nurkiem i falami (`tygrys/grafiki/miniatura/ref_uklad.png`)
  + prompt „same composition and scratchboard style, redraw the animal as a TIGER, same pose, paw forward, jaws open, NO bubbles; small hunter (Corbett) on the right aiming a rifle”.
  Człowiek wygenerowany od razu w tym samym obrazie (spójny styl, bez wklejania). Fale z paszczy: `tygrys/grafiki/miniatura/_fale.py surowe wyj 712 420 150 278 6 34 8 150 55`,
  kropki `lampart/grafiki/_kropki.py … 0.4`, napis `srodek` „NIE ZOBACZYSZ” + czerwone „GO..” (Montserrat 100, BEZ spacji na końcu `bialy` — komponent sam ją daje).

## 20. Lekcje z filmu „mors” (24.11.2026) — wodny, najtańszy dotąd
- Trzynasty long tym przebiegiem: `~/longi/mors/` (17:15 lektora + reklama v6b = 17:54, 173 sceny, 7 agentów g1–g7 + g0 koordynatora, bez wstawek). Oddany jako FCPXML
  (`zloz.py --bez-podgladu`), bez podglądu i miniatury. `sprawdz_k.py`: 0 problemów, 0 ODDECH. Archiwum: `mors/src_archiwum/`.
- **Kredyty 3285** (Mikołaj: „mniej, jakość ta sama”): 3 arkusze gpt-image-2 z referencją `s4dDMBeZNHRVfjj9vjsA` (3 x 420, 16 sprite'ów: mors_plywa/przod/atak/spi/matka/dno/mlody,
  nurzyk, malz, wiking, mysliwy_inuit, okret, pomnik, szachy, kiel, dron) + 3 utwory po 45 s (3 x 675). Czwarty utwór (D, zakończenie) wzięty z `polarny/muzyka/zrodla/D.mp3` (0 kr).
  Łodzie, ludzi, niedźwiedzie, psy, helikopter — z biblioteki. Arkusze wyszły za 1. razem (1280x720, sprite'y 140–910 px).
- Wspólne elementy wodnego filmu: `src/silnik/ms.tsx` — `Przystan` (norweski port: Morze + skaliste wzgórza z kolorowymi domkami albo `miasto` = pierzeja kamienic,
  drewniany pomost, `pomostY(woda)` = stopy na pomoście), `Lodka` (pusta łódź SVG 'biala'|'drewno'), `MorsNaLodzi` (łódź z leżącym zwierzęciem, `tonie` = idzie na dno,
  zwierzę zsuwa się i zostaje na wodzie), `Lezakowisko` (plaża zatłoczona zwierzętami, widok lekko z góry, `panika` = ucieczka do wody z pyłem, `sztorm`, `gory`),
  `DnoMul` (muliste dno z małżami). Agenci dołożyli `ms_g1…ms_g7.tsx` (m.in. `Klif` z nurzykami, `Urwisko`, `LasLato`, `SiatkaAtakow`, skuter śnieżny, mapka przez 180°).
- **Pułapki sprite'ów:** `lodz` to szalupa wielorybnicza z załogą (pusta łódź = `Lodka`), `kobieta_kosz` to kobieta w sari z koszem na głowie (grzybiarka = `erin`),
  `skrzynia` to skrzynia biegów, tło `tajga.jpg` jest zimowe (lato = `LasLato` z ms_g7). `MapkaWstawka`/Mercator ucina Wyspę Wrangla i Czukotkę na 180° (`MapkaObrot` w ms_g4).
- Ptasi klif z równymi półkami wyglądał jak blok z oknami — półki rzadsze, krótsze i rozrzucone (poprawione w `Klif`).
- Pomyłka lektora potwierdzona dwoma modelami Whispera („ponad 50 metrów” zamiast 500) → na ekranie bez liczby; lista w `mors/davinci/OPIS_I_TAGI.md`.
- **Miniatura morsa (420 kr, za 1. razem, na prośbę Mikołaja po oddaniu):** wzór Mikołaja („IT KILLS ORCAS”, 640x480 z czarnymi pasami → kadr y 60–420, x2)
  z zamalowanym napisem, strzałką, falami i nurkiem = jedyna referencja (`mors/grafiki/miniatura/ref_uklad.png`) + prompt „same composition and scale, change
  the walrus SLIGHTLY: rounder head, bushy moustache pad, straighter tusks; same flipper; right 40% empty black”. Potem `mors/grafiki/miniatura/_miniatura_mors.py`
  (= polarny `_miniatura2.py` z wielokątami pyska w env `POLY`): `surowe_v1.png 600 420 930 430 tlo_v2.png 130 340 10 42 200 110 7`, kropki 0.4,
  napis `prawo` + `wiersze` „ZATAPIA” / czerwone „ŁODZIE” (Montserrat 102, tx 34, ty 26 — przy 112 napis wchodził na głowę), strzałka `[1060,262,1080,410,872,388]`.
  v2 (0 kr, „dodaj ON przed ZATAPIA w tej samej linii, morsa minimalnie mniejszego”): surowe x0,94 od lewego dolnego rogu (`surowe_v2.png`), paszcza 564 438,
  fale `… 125 330 10 42 200 110 7`, nurek bez zmian (930 430), napis „ON ZATAPIA” / „ŁODZIE” Montserrat 96, tx 30, ty 22, strzałka `[1060,250,1080,405,860,392]`.

## 21. Lekcje z filmu „pseudorka” (orka karłowata, 26.11.2026) — wodny, 3285 kr
- **Kredyty: 3285** (3 arkusze gpt-image-2 po 420 = 1260 + muzyka 3x675 = 2025; czwarty utwór D wzięty z kalmara za 0). Bez podglądu i bez miniatury (prośba Mikołaja).
- **Rama filmu z tytułu:** „dlaczego nigdy nie chciałbyś jej spotkać” rozpisane na trzy miejsca (plaża / pod wodą / łódź). Motyw `TrzyMiejsca` w `src/silnik/pk.tsx` wraca w kluczowych scenach.
  Wspólne elementy: `Plaza` (niebo noc|swit|pochmurno|dzien, wielokątne skały, wyrzucone zwierzęta), `StadoPk`, `Takla` (lina z hakami), `Swiatla` (reflektory longlinera).
- **Cięcie reklamy w środku słowa:** Whisper skleił czasy słów na granicy reklamy („łodzi.” + „Zacznijmy”). Poprawka w `src/dane/slowa.json`: koniec słowa przed i start słowa po
  przesunięte do prawdziwej ciszy (tu 190,1 / 190,4) → cięcie na 190,3. Zawsze sprawdź ciszę na granicy REKLAMA (`ffmpeg silencedetect` w oknie ±1 s).
- **rozwiaz.py nie łapie fraz z liczbami** („5 -metrową”, „12 ,5”, „3 ,5 %”, „68%”): Whisper tnie liczby na tokeny. W `od` dawaj krótką frazę bez liczby.
- **zsh nie dzieli `$VAR` na słowa:** listy scen do `renderuj.mjs`/`siatka.py` podawaj przez `xargs` z pliku albo `$(python3 -c "print('\n'.join(...))")`. Uwaga na zera: id to `s01…s09`, nie `s1`
  (render poszedł z `s1`… → „Could not find composition”). Najprościej: `renderuj.mjs --brakujace`.
- `siatka.py` bez `PROJEKT=<film>` kończy się `ValueError`. Timeout przeglądarki („Timed out after 30000ms”) przy pojedynczej scenie = po prostu powtórz (`--brakujace`).
- Pomyłki lektora sprawdzone drugim Whisperem (large-v3) w oknach z liczbami. Na ekranie bez błędnej liczby; lista w `pseudorka/davinci/OPIS_I_TAGI.md`.
- **Miniatura pseudorki (420 kr, za 1. razem, 27.11):** wzór Mikołaja „IT CHOSE YOU..” (głowa z prawej, nurek z lewej) odwrócony na nasz schemat. Jedyna referencja
  to sprite z filmu (`pk_bok` x6, nos na 880/455, `pseudorka/grafiki/miniatura/ref_uklad.png`) w wielkości ze wzoru, a w prompcie „same framing and scale,
  keep the look, ONE CHANGE: mouth wide open, conical teeth, drips”. Orka wyszła jak w filmie. Potem tło 24 px w dół, czarny nurek z latarką
  (`_miniatura_pk.py <tlo> 745 490 920 385 <out>` = mors bez fal), kropki 0.4, napis `srodek` „WYBRAŁA” + czerwone „CIEBIE” (100, ty 10),
  strzałka `[995,140,1140,300,1062,470]`. Wynik: `pseudorka/davinci/PSEUDORKA_miniatura.jpg`.
  **Mikołaj odrzucił gładką orkę z filmu:** „bardziej do wzoru, w takim stylu zawsze robimy” → miniatura ZAWSZE jako rycina (biała kreska i kropki na czerni),
  nie malowany sprite z filmu. v2 (+420 kr): referencja = wzór Mikołaja wykadrowany do 16:9 (y 60–420), x2, ODBITY (zwierzę z lewej), napis, strzałka i nurek
  zamalowane na czarno (`ref_wzor_lustro.png`), prompt „redraw as fresh sharp scratchboard engraving, same style, composition and scale”. Tło 20 px w dół,
  nurek `_miniatura_pk.py tlo_v3.png 760 470 920 385`, napis i strzałka bez zmian.
  v3 (0 kr, „bez kropli wody, lekko w lewo”): krople spod szczęki zamalowane wielokątem pod linią żuchwy (`surowe_v2_bez_kropli.png`),
  orka 50 px w lewo (`paste(-50, 20)`), nurek `_miniatura_pk.py tlo_v4.png 715 470 920 385`.

## 22. Lekcje z filmu „rekin_tygrysi” (29.11.2026) — wodny, pierwszy z prawdziwymi klipami bohatera, 3285 kr
- Czternasty long tym przebiegiem: `~/longi/rekin_tygrysi/` (16:16 lektora + reklama v6b = 16:55, 184 sceny, 7 agentów g1–g7 + g0 koordynatora). Skrypt bez filmu źródłowego,
  z researchu (3 agentów, `research/FAKTY_*.md`), v1 3099 słów za długi → v2 2420 słów (Mikołaj: „3099 to za dużo”). Oddany jako FCPXML bez podglądu i miniatury.
- **Kredyty 3285:** 3 arkusze gpt-image-2 z ref `s4dDMBeZNHRVfjj9vjsA` (rt_paszcza/dol/gora/mlody/zab, deska_ugryziona, plywak, bethany, billy_mata, wingfoil, holland,
  zolw, diugon, przedrzezniacz, albatros_mlody, hobson, brady) + 3 utwory po 45 s; D = `delfin/muzyka/zrodla/D.mp3`. Estimate muzyki znów pokazał 1237 za utwór, realnie 675.
- **Prawdziwe klipy (Mikołaj: tylko bohater, kilka, bez znaków wodnych, bez martwych zwierząt):** agent `video-scout-yt` (~40 min) dał 4 czyste klipy rekina:
  2 z Wikimedia (Pfleghar, CC BY 3.0 → podpis w opisie), 2 ze zwykłego YT (zgłoszone Mikołajowi). Sceny K robi koordynator w g0: `<Klip plik start najazd />` bez napisów.
  Klip wychodzi 9–12 s, scena 3,5–10 s — `start` dobierasz po `_kontrola_<nazwa>.jpg`. **`stille.mjs` NIE widzi klipów** (lekki public bez filmów → „BRAK KLIPU”) — sprawdzasz na renderze.
- **Silnik `src/silnik/rt.tsx`:** `OdSpodu` (widok spod wody: ciemna sylwetka sprite'a na jasnej powierzchni + `rt_dol` wznoszący się od dołu) i `Krazenie` (rekin z góry po okręgu,
  korekta kąta sprite'a +29°). Agenci dołożyli `rt_g1…rt_g7.tsx` (fale, rafa, zoladek, akwarium 1935, tatuaż, most, auto z lat 30., wiliwili, mapy z regionami).
- **Whisper:** `venv_whisper/bin/mlx_whisper` miał shebang do skasowanego `ASHTON_MONTAZ` („No such file or directory”) — poprawiony na `venv_whisper/bin/python3`. 16 min głosówki ~20 min.
  **NIE czekaj pętlą `until ! pgrep -f "mlx_whisper"`** — pgrep łapie własną pętlę (tekst komendy) i czeka w nieskończoność. Czekaj na PID (`kill -0 <pid>`) albo na plik json.
- Głosówka bez luk >1,5 s (`rekin_tygrysi/_slowa.py`: whisper json → slowa_raw.json + transkrypt + raport luk). Cięcie reklamy w ciszy od razu (143,7 s).
- Agenci sami raportowali przesunięcia wejść (ODDECH) i uproszczenia; `sprawdz_k.py` nie łapie `k('słowo')` trafiającego we wcześniejsze podobne słowo (np. „październikowy” vs „października”) — w briefie każ sprawdzać `slowa_sceny.py`.
- **Miniatura rekina tygrysiego (420 kr, za 1. razem, 29.11):** wzór Mikołaja = nasza miniatura grenlandzkiego (`~/Movies/longi/grenlandzki/GRENLANDZKI_miniatura.jpg`).
  Referencja = ta miniatura z zaczernionym napisem (y<178) i całą prawą częścią (x>872: strzałka, nurek, stożek latarki) → `rekin_tygrysi/grafiki/miniatura/ref_uklad.png`,
  wgrana przez `creative_create_asset_upload` + PUT + `finalize` (flow_id → node). Prompt „redraw as fresh sharp scratchboard engraving… same composition, framing and scale, ONE CHANGE: TIGER SHARK…”.
  Nurek wycięty 1:1 z grenlandzkiego BEZ mocnej latarki (`_miniatura_rt.py`: kadr 1109–1190 × 536–632, punkt latarki przygaszony, wklejony „lighter”).
  Napis bez pełnego `public/` (szybko, bez śmieci w TMP): `npx remotion still miniatura out.png --public-dir=<tmp z film/miniatura_rt.png> --props='{"bialy":"ON ZJADA","czerwony":"WSZYSTKO","rozmiar":94,"ty":52,"srodek":true,"strzalka":[1120,168,1215,290,958,368]}'`
  (rozmiar 112 wychodził poza kadr przy 17 znakach). Strzałka od końca napisu łukiem do pyska rekina. Wynik: `rekin_tygrysi/davinci/REKIN_TYGRYSI_miniatura.jpg`.
  v2 (+420 kr, „bardziej w miejscu grenlandzkiego, dodaj płetwę na górze, nurek większy, więcej kropek jak przy nim”): rekin przesunięty w PIL (−60, +48 → `surowe_v1_przes.png`),
  na grzbiecie narysowana SZARA płetwa-znacznik (wielokąt z krzywych: tylna krawędź wklęsła, przednia wypukła) → ref, prompt „keep exactly as it is… ONE CHANGE: the grey placeholder
  becomes the real first dorsal fin, same engraved style and stripes”. Wyszło za 1. razem (płetwa wchodzi pod napis „ON”). Nurek x1,3 i kropki: `_miniatura_rt.py surowe_v2.png tlo_v2.png 1.3 90`
  (90 kropek na 100 tys. px tylko na czerni — tyle mierzy się przy grenlandzkim; jasność 60–210, 18% podwójnych). Napis bez zmian, strzałka `[1120,168,1220,300,905,400]`.
  **v3 (+655 kr) — Mikołaj odrzucił v1/v2: „ma wyglądać jak ten z filmu, a nie kosmita; płetwa nie tak wysoko przy głowie; nie tyle pasków”.** Lekcja: przy miniaturze
  rysowanej z cudzego zwierzęcia (grenlandzki → tygrysi) model zmyśla anatomię. Działa: ref 1 = SPRITE Z FILMU (`rekin_tygrysi.png` x2,75, szaro, pysk na 920/430,
  `ref_film.png`) = kształt i proporcje; ref 2 = miniatura grenlandzkiego bez napisu = TYLKO technika rytu („do not copy its animal”). Model wydłużył pysk do x 1020 →
  lokalnie x0,9 od (0,400) (`surowe_v3s.png`), potem `_miniatura_rt.py … 1.3 90`, napis jak wyżej, strzałka `[1120,168,1215,290,958,392]`.
  Od razu tak rób miniaturę każdego zwierzęcia: sprite z filmu jako kształt + nasza gotowa miniatura jako styl (655 kr), a nie przerabianie cudzego zwierzęcia.
  **v4 (+655 kr) — Mikołaj odrzucił v3: „styl jak nasze miniaturki, nie gładkie zwierzę; pod kątem jak grenlandzki, delfin i orka; lekko większy”.** Zadziałało:
  ref A = `delfin/davinci/DELFIN_miniatura.jpg` z zaczernionym napisem (x>290, y<228) i prawą częścią (x>850) = układ, lekki kąt 3/4, gęsty ryt; ref B = sprite z filmu
  powiększony x2 na czerni (`ref_anatomia.png`) = anatomia. Prompt: „FIRST = composition, angle, technique (rough dense scratchboard, NOT smooth)… replace the dolphin with a TIGER SHARK
  whose anatomy matches SECOND… slightly LARGER, faint stripes, mouth slightly open”. Uwaga: API listuje referencje w odwrotnej kolejności niż `connect_from`, a i tak wyszło dobrze.
  Pysk wyszedł do x 1030 → całość −60 px w PIL (`surowe_v4s.png`), nurek `_miniatura_rt.py surowe_v4s.png tlo_v4.png 1.3 90 30 15`, strzałka `[1120,168,1215,285,1005,368]`.
  **Zasada na przyszłość: tło miniatury = nasza miniatura delfina/orki/grenlandzkiego jako układ + technika, sprite z filmu jako anatomia. Od razu, bez prób z gładkim sprite'em.**
  v5 (0 kr, „umieść go tam jak grenlandzkiego, daj nurkowi latarkę”): surowe_v4 przesunięte (−157, +43) → pysk na ~870/430 jak u grenlandzkiego (`surowe_v4g.png`);
  nurek RAZEM ze stożkiem latarki z grenlandzkiego, stożek przygaszony do 60% i wygaszony na końcu: `_miniatura_rt2.py surowe_v4g.png tlo_v5.png 1.2 0.6 90 1165 590`
  (czerwoną strzałkę z wycinka usuwa kolor + prostokąt y<538, x>1128 — sam kolor zostawiał ciemną obwódkę). Strzałka `[1120,168,1210,280,915,395]`.
  v6 (+420 kr, „bardziej pod kątem jak grenlandzki, minimalnie; lekko jaśniejszy od prawej; minimalnie większy, ale bez przesuwania w prawo”): ref = `surowe_v4g.png`
  (1 ref), prompt „keep exactly… ONE SMALL CHANGE: turn head very slightly more toward the viewer (10–15°)”. Potem `_powieksz_swiatlo.py surowe_v5.png surowe_v5p.png 1.06 0.14`
  (powiększenie wokół wykrytego czubka pyska, więc pysk nie ucieka w prawo; światło = mnożenie jasności rampą od x 250 do pyska, czerń zostaje czarna),
  potem `_miniatura_rt2.py surowe_v5p.png tlo_v6.png 1.2 0.6 90 1165 590`, strzałka `[1120,168,1210,280,905,390]`. Miniatura razem: 420+420+655+655+420 = 2570 kr (za dużo — patrz zasada wyżej).
  v7 (0 kr, „mniej pod kątem lekko, minimalnie do prawej, lekko większy napis”): powrót do pozy v4 (`surowe_v4g.png`) + `_powieksz_swiatlo.py … 1.06 0.14`
  + skala 1,021 od LEWEJ krawędzi (y 432) zamiast przesunięcia (przesunięcie paste(+18) odsłaniało czarny pasek przy lewej krawędzi), `_miniatura_rt2.py surowe_v4pr.png tlo_v7.png 1.2 0.6 90 1165 590`,
  napis Montserrat 101, ty 46, strzałka `[1135,172,1220,285,935,392]`. Wynik = finał `REKIN_TYGRYSI_miniatura.jpg`.
- **Druga miniatura rekina (+655 kr, „połącz styl naszych miniaturek z lekko realniejszym rekinem, bez koloru, jak grenlandzki”):** ref A = finalne tło v7 (`surowe_v4pr.png`, poza),
  ref B = grenlandzki bez napisu (realizm: pełna skala szarości, pory skóry, oko z odblaskiem, światło z prawej). Wynik powiększył rekina (pysk x 953) → −62 px w PIL + `convert('L')`,
  `_miniatura_rt2.py surowe_m2s.png tlo_m2.png 1.2 0.6 90 1165 590`, napis i strzałka jak v7. Plik: `davinci/REKIN_TYGRYSI_miniatura_2.jpg` (pierwsza bez zmian). Film + miniatury: 6510 kr.
  v3 napisu (0 kr, 30.11, „napis jak w morsie”): to samo `tlo_m2.png`, `prawo` + `wiersze` „ON ZJADA” / czerwone „WSZYSTKO”, Montserrat 96, tx 30, ty 22,
  strzałka `[1100,232,1130,400,950,396]` → `davinci/REKIN_TYGRYSI_miniatura_3.jpg`.

## 23. Lekcje z filmu „kaszalot_glebia” (02.12.2026) — wodny, „im głębiej, tym groźniejszy”, 8 prawdziwych klipów, ok. 3,75 tys. kr
- Piętnasty long tym przebiegiem: `~/longi/kaszalot_glebia/` (13:29 lektora + reklama v6b = 14:08, 135 scen, 7 agentów g1–g7 + g0 koordynatora). Oddany jako FCPXML
  (`zloz.py --bez-podgladu`), bez podglądu i miniatury. `sprawdz_k.py`: 0 problemów, 0 ODDECH. Archiwum: `kaszalot_glebia/src_archiwum/`. Od głosówki do FCPXML ok. 2,5 h.
- **Rama „schodzimy w głąb” (wzór na każdy film o głębokości):** `src/silnik/kg.tsx` — `Glebia m={metry} doM?` (kolor wody liczony z metrów, od ~500 m sama bioluminescencja),
  `Glebokosciomierz` (HUD w lewym górnym rogu z licznikiem), `KaszalotG` (etapy wyglądu 0–3 od głębokości + `przejscie` = płynna przemiana), `DrabinaGlebi` (skala pierwiastkowa z rekordami).
- **„Postać coraz groźniejsza z głębokością” (prośba Mikołaja, ref. Depth Theory CzVCh4nkMpw):** JEDEN arkusz 2K 1:1 (882 kr) z referencją = stary sprite bohatera na #00FF00,
  prompt „THREE versions of THIS SAME whale, stacked in three rows, identical pose/silhouette… progressively more intimidating… subtle, NOT a fantasy monster”. Etapy nałożyły się
  prawie 1:1 (IoU 0,93–0,97 przy wyrównaniu do lewego górnego rogu), więc przenikanie bez duchów. Sprite'y `kaszalot_e1..e3` + `paszcza_gleboko` są w bibliotece.
- **Prawdziwe klipy „tam, gdzie kamera nagrała” (Mikołaj: szukaj realnego nagrania tego konkretnego momentu):** agent `video-scout-yt` (~12 min) znalazł wszystkie: Nautilus/Hercules 2015,
  kamera na linie SEASWAP 2006 (480p, crop górnej części bez znacznika daty — czytelna szczęka z zębami), oryginał z Mauritiusa z Instagrama (pion → pas 16:9). Ciemny klip ROV:
  `jasnosc` 1,3 + `transform: scale(1.75)` z `transformOrigin` na zwierzęciu w g0. Licencje: część na zwykłej licencji (opisane w OPIS_I_TAGI).
- Sprite `nurkujacy` to nurkujący KASZALOT, nie człowiek (pomyłka w briefie, agenci to wyłapali). Nurek pionowo = obrócony `nurek` / `nurek_lina`.
- Whisper zgubił 28 s w środku (luka 685–715 s) i w to miejsce wstawił powtórzone słowa z dalszej części — po każdej luce > 1,5 s sprawdź słowa za luką i usuń duplikaty.
- Pomyłki lektora sprawdzone `whisper-large-v3-mlx`: „z około 90 metrów” (9 m), „tuż nad nadrożem” — na ekranie bez nich, lista w OPIS_I_TAGI.
- Muzyka: 3 nowe utwory po 45 s (A tajemnica, B ciekawość, C mrok; 3 x 675) + D z `kalmar/muzyka/zrodla` (0 kr), 9 części w `kaszalot_glebia/muzyka/petle.py`.

## 24. Lekcje z filmu „megalodon” (06.12.2026) — prehistoryczny, rama „miarka + lupa”, 6 prawdziwych ujęć, 3285 kr
- Szesnasty long tym przebiegiem: `~/longi/megalodon/` (11:15 lektora + reklama v6b = 11:53, 122 sceny, 7 agentów g1–g7 + g0 koordynatora). Oddany jako FCPXML
  (`zloz.py --bez-podgladu`), bez podglądu i miniatury (miniatury zrobiła osobna sesja). `sprawdz_k.py`: 0 problemów, 0 ODDECH. Archiwum: `megalodon/src_archiwum/`. Od głosówki do FCPXML ok. 2 h.
- **Whisper MLX padał (06.12):** `import mlx.core` = SIGTRAP w `metal::Device` (mlx 0.32.4) → `pip install -U mlx mlx-metal` (0.32.5) pomogło; potem brak `libllvmlite.dylib`
  → `pip install --force-reinstall --no-deps llvmlite numba`. Whisper MLX odpalaj z `dangerouslyDisableSandbox` (w sandboxie nie ma GPU). Na końcu dopisał 6 halucynacji („Zostaw się zanim”) — wytnij.
- **Rama filmu o rozmiarach:** `src/silnik/mg.tsx` — `Miarka` (taśma 0–25 m, sylwetka skalowana do długości, `kroki` = zmiany długości z rokiem w chipie), `Lupa` (szkło z zawartością
  przyciętą do koła, rama „im bliżej, tym mniejsze”), `KragSlojowy` (krąg rekina ze słojami / krążek z boku), `Piec` (plomień „ciepłe ciało” z paliwem). Do ponownego użycia.
- Mioceńskie ciepłe morze = `Woda tlo="peru"` z livyatana. 3 arkusze z ref `s4dDMBeZNHRVfjj9vjsA` za 1. razem (megalodon_paszcza/dol/smukly/mlody, szczeka_przod, pinocetus, manat,
  rekin_cytrynowy, tawrosz, rekin_olbrzymi, steno, pliniusz, kolumb, nurek_zab, rybacy, gablota). Muzyka: 3 nowe utwory po 45 s + D z `livyatan/muzyka/zrodla` (0 kr).
- **Prawdziwe ujęcia przy wymarłym zwierzęciu (Mikołaj: „real klipy przy zębach albo w muzeum”):** zwiad (`video-scout-yt`, ~45 min) dał ząb w dłoni, ząb przy zębach żarłacza (zdjęcie CC BY-SA),
  skan szczęki AMNH 1909 (PD), szczękę Bertucciego w muzeum w Dallas (rozmyte napisy JLG), nurka z zębem z Cooper River. Kręgosłupa z Brukseli nie ma w wolnym materiale → animacja.
  Jedno nagranie (szczęka Bertucciego) użyte dwa razy: inne okno + w pierwszym zbliżenie `scale(1.3)`.
- Manat jako „wymarły rodzaj” w siatce ikon — błąd agenta (manaty żyją); przy siatkach „wymarło X” sprawdzaj, które ikony szarzeją.

## 25. Drganie liczb i linii — naprawione w silniku (06.12.2026, uwaga Mikołaja)
- **Objaw:** „liczby na wykresach albo liniach zaczynają wibrować”. **Przyczyna (zmierzona):** `Woda`, `Glebia`, `Papier`, `Skan` i kilka innych teł skalowały CAŁĄ treść
  sceny 1 → 1,04 (najazd). Przy takim powolnym skalowaniu Chrome co klatkę inaczej przyciąga glify i cienkie linie do pikseli: napis „144 000” w s72 megalodona drgał
  (31 zmian kierunku na 59 klatek, skoki do 1 px). Sztuczki CSS (`will-change`, `translateZ(0)`, `text-rendering: geometricPrecision`) NIE pomagają, render 2x pomaga tylko dużym napisom.
- **Naprawa:** najazd tylko na tło. `Ocean` ma `skala` (promienie i drobinki), `Woda`/`Glebia`/`Rzeka` przekazują tam `k`, a `children` są bez skali; `Papier`, `Skan`, `Sawanna`,
  `TloRTG` (kg_g7), `Termo` (lv_g5) też bez skalowania treści. `Morze` i `Teren` od dawna tak działają. Stare zachowanie: `najazdTresci` (Woda/Glebia/Papier/Skan) — tylko bez tekstu.
  Wynik: migotanie napisu w s72 z 91,8 do 0,9, tytuł wykresu s114 z 96,9 do 3,7.
- **Dla agentów** (blok w `ZASADY_SCEN_wzor.md`, kopiuj do briefu): żadnego zoomu kamery na kontenerze z napisami/wykresami; najazd na postać = skaluj sam sprite;
  linie ≥ 2 px, podpisy osi ≥ 22 px, liczby przez `Licznik`.
- Pomiar drgania (gdyby wróciło): druga różnica czasowa pikseli w wycinku z nieruchomym napisem, `abs(f[t+1] − 2f[t] + f[t−1])`, średnia ×100 — < 5 dobrze, > 50 drga.

## 26. Lekcje z filmu „wieloryb_skrzela” (11.12.2026) — zwierzęta AKTYWNE + wstawki 3D z Blendera, 1641 kr
- Siedemnasty long: `~/longi/wieloryb_skrzela/` (13:45 lektora + reklama v6b = 14:21, 147 scen, 7 agentów g1–g7 + g0 koordynatora + 2 agenty 3D + zwiad klipów).
  Oddany jako FCPXML (`zloz.py --bez-podgladu`). `sprawdz_k.py`: 0 problemów, 0 ODDECH. Archiwum: `wieloryb_skrzela/src_archiwum/`.
- **Kredyty 1641** (najtaniej dotąd): 3 arkusze gpt-image-2 z ref `s4dDMBeZNHRVfjj9vjsA` na flow `2us31wJR9M3xnAcMy9bM` po **210 kr** (cena spadła z 420) + 3 utwory po 45 s po **337 kr**
  (flow `NqhpAiSC5gETt3ajwzHt`), D = `polarny/muzyka/zrodla/D.mp3`. Referencji `s4dDMBeZNHRVfjj9vjsA` nie da się dodać do nowego flow — generuj NA flow `2us31wJR9M3xnAcMy9bM`.
- **Zwierzęta AKTYWNE (prośba Mikołaja: „więcej ruchu, paszcza też”)** — `src/silnik/ws.tsx` → `Aktywny` (zamiast `Zwierze`): fala przez całe ciało, pitch, pchnięcie, `tryb` plyw|chod|stoi|dryf,
  `paszcza` (0..1 albo klucze) i `klap` (samo kłapie). Żuchwa odcięta z 12 sprite'ów: `wieloryb_skrzela/_zuchwy.py` (linia ust jako łamana w `CFG.linia`, `gl` = głębokość żuchwy, `kat`)
  → `public/film/ruch/<n>_cialo.png` + `_zuchwa.png` + `src/silnik/ws_dane.ts`. Wnętrze pyska rysowane w canvasie między linią ust a obróconą żuchwą (wklęsły przód, język, fiszbiny u humbaka/płetwala).
  Automatyczne szukanie linii ust (najciemniejsza ścieżka) NIE działa (łapie obrys) — linię ust odczytaj z powiększonej siatki głowy (`pyski.png`) i wpisz ręcznie.
  Nowe zwierzę z paszczą = dopisz do `CFG` w `_zuchwy.py` i uruchom. Do tego `PionOddechu`, `Zbiornik`, `Etap`, `KartaGenu`, `Wydmuch`, `SkrzelaRuch`, `Klip3D`.
- **RUCH CIAŁA LEKKI, NIE TRZĘSIENIE (Mikołaj po obejrzeniu, 11.12.2026: „jest klasa, ale aż tak się nie muszą trząść te zwierzęta, takie lekkie ruchy by wystarczyły”).**
  Pierwsza wersja trzęsła: fala do 36 px, obrót 2,2°, pchnięcie 2× na cykl, a `chod` podskakiwał prawie 3× na sekundę (błąd `sin(faza·π/2)`).
  Teraz cały ruch liczy JEDNA funkcja `ruchCiala()` w `ws.tsx`, z wyciszeniem `SPOKOJ` (fala ×0,45, obrót ×0,35, pchnięcie ×0,25, unoszenie ×0,6, tempo ×0,7, maks. 0,8 uderzenia/s, `sila` maks. 1).
  Paszcza bez zmian, bo się podobała. Nakładki, które jadą z ciałem (`Przyczep`, `naCiele`, `ruchPlyw`, `ruch` w g5), wołają `ruchCiala()` zamiast kopiować wzór.
  Agenci skopiowali wzór w 5 miejscach i przy zmianie trzeba było przepinać wszystkie. **Nie kopiuj wzoru ruchu, importuj `ruchCiala`.**
  `sila`/`tempo` powyżej 1 w scenach nic już nie dają ponad limit; do akcji (atak, kłapnięcie) używaj paszczy i ruchu po ekranie, nie trzęsienia ciała.
- **Miniatura ze wzoru Mikołaja (11.12):** jego obrazek (kaszalot ze skrzelami, „WHY NOT THIS?”) wgrany na flow `2us31wJR9M3xnAcMy9bM` i `creative_edit_image`
  gpt-image-2.5-sunburst 16:9 1K, „recreate this composition, replace with X, no text”: **216 kr za wariant** (szacunek pokazywał 433, faktycznie mniej). Wziąłem 2 warianty.
  Napis w PIL: `wieloryb_skrzela/grafiki/miniatura/napis.py`, Montserrat Black z `narzedzia/fonty/Montserrat-VF.ttf`. Pozycja zmierzona ze wzoru: wersaliki 9,8% wysokości, skok 12,9%, x 3,3%.
  Gdy napis wchodził na grzbiet, zsunąłem tło 70 px w dół, zamiast generować od nowa.
- **Błąd naprawiony:** `Aktywny` z `od` w przyszłości nie montował canvasu, więc `delayRender` wisiał (timeout renderu). Teraz zwalnia render, gdy obrazy są wczytane.
- **Wstawki 3D (Blender 5.1 headless, EEVEE, 1920x1080)**: brief `wieloryb_skrzela/3d/BRIEF_3D.md` (wspólny styl + oś czasu każdej wstawki co do sekundy ze słów lektora), 2 agenty po 3 wstawki,
  mp4 do `public/film/3d/`, scena T = `Klip3D plik start` + napisy Remotion na słowa (render bez tekstu, górne 18% kadru wolne). Jeden render może obsłużyć kilka scen (oszczedzanie: s03, s57–s59, s117 z różnym `start`).
  Tempo 2–8 s/klatkę przy dwóch Blenderach naraz; razem ok. 2290 klatek. **Mac w nocy zasnął mimo `caffeinate -dims` (porcja 60 klatek trwała 5 h)** — przy długich renderach Mikołaj musi zostawić Maca otwartego/na zasilaczu.
  Dopóki 3D się renderuje: sceny T renderują się z planszą „3D W RENDERZE”, FCPXML składasz od razu, a potem tylko `renderuj.mjs` scen T (ten sam plik, ta sama długość).
- Dopisywanie do `SPRITE`: koniec mapy to `\n} as const;` PO `export const SPRITE` (pierwsze `} as const;` w pliku to `clamp`) — inaczej skrypt dopisze setki duplikatów i wywróci tsc wszystkim agentom.
  Teraz w SPRITE są też: koala, wombat, neandertalczyk, jelen, mamut, smilodon i inne sprite'y z niedźwiedzia.
- Prawdziwe klipy: wolnej zyfii i ataku z pyskiem nie ma (zwykły YT, krótkie okna), NOAA dał wydmuch V wala japońskiego (PD). Klip krótszy niż scena (otwor 6,77 s) = `start` ≈ 0.

## 27. Lekcje z filmu „orka_najmniejsza” (14.12.2026) — wzór wieloryba (Aktywny + 3D + klipy), 1851 kr
- Osiemnasty long: `~/longi/orka_najmniejsza/` (11:01 lektora + reklama v6b = 11:40, 131 scen, 7 agentów g1–g7 + g0 koordynatora + 2 agenty 3D + zwiad klipów).
  Oddany jako FCPXML (`zloz.py --bez-podgladu`). `sprawdz_k.py`: 0 problemów, 0 ODDECH. Rama filmu w `src/silnik/on.tsx`: `Basen1963` (basen oceanarium z klifem, palmami
  i `FiltrRetro`), `FiltrRetro` (ciepły odcień + winieta + ziarno na sceny z lat 50./60.), `PolkaCzaszek` (muzealna półka z 1–3 czaszkami i zawieszkami „?”), `Akta` (teczka sprawy
  z pieczątką i listą dowodów), `Tablica` (bilans w dwóch kolumnach), `Chip`. Agenci dołożyli `on_g1…on_g7.tsx`.
- **Kredyty 1851:** 4 arkusze gpt-image-2 z ref `s4dDMBeZNHRVfjj9vjsA` (flow `2us31wJR9M3xnAcMy9bM`) po 210 kr, wszystkie za 1. razem (18 sprite'ów: feresa + żuchwa, feresa_pion/przod/mlode,
  melonoglowy + żuchwa, rekin_foremkowy, czaszka_feresa, karen_pryor, flower, yamada, weterynarz, lowca_kona, ciezarowka, radio_1963, apartamenty, skrzynia_drewno, slimak, foremka)
  + 3 utwory po 45 s po 337 kr (flow `NqhpAiSC5gETt3ajwzHt`). D, E, F, G za 0 z biblioteki (polarny D, pseudorka A i B, wieloryb_skrzela B).
  **Muzyka:** jedna 40-sekundowa pętla na więcej niż ok. 90 s robi się monotonna — dobierz za 0 kr utwór o tym samym nastroju z innego filmu (A = tajemnica, B = ciekawość, C = mrok, D = nadzieja).
- **Whisper MLX znowu padał (14.12):** SIGTRAP w `mlx::core::metal::Device()` już przy `import mlx.core`, mimo najnowszego mlx 0.32.5 — pomogło
  `venv_whisper/bin/python -m pip install --force-reinstall --no-deps --no-cache-dir mlx mlx-metal`, a potem brak `libllvmlite.dylib` → to samo dla `llvmlite numba`. Odpalaj poza sandboksem.
  Pusty `whisper.log` + exit 133 = właśnie ten błąd.
- **Mac zasnął w nocy w trakcie pracy agenta zwiadu** (i potem chwilowo nie było sieci) — pobrane źródła zostają, agenta wznawiasz `SendMessage` z opisem, gdzie skończył.
- **Kolizja nazw klipów:** `public/film/klipy/powierzchnia.mp4` należał do kaszalota — agent zapisał nasz jako `powierzchnia_orka.mp4`. W briefie zwiadu dawaj nazwy z przedrostkiem filmu.
- **Nowe tło `tla/kii.jpg`** (= `kumaon` z wymalowanymi w PIL ośnieżonymi Himalajami, zamglone pasma gór) — do Japonii i gór umiarkowanych bez śniegu; dopisane do `TloTg` w `tg.tsx`.
- **3D: anatomia czaszki.** Agent zrobił czaszkę orki najmniejszej z długim wąskim dziobem i gęstym rzędem zębów (wyglądała jak czaszka zwykłego delfina, a lektor mówi „duże zęby i mało”).
  W briefie 3D podawaj proporcje liczbowo (np. długość pyska ≈ długość puszki mózgowej) i ile zębów ma być WIDAĆ w kadrze, a po renderze porównaj ze sprite'em.
- Agenci wpisują zmyślone tytuły na `KartaPracy` (np. „14 OREK Z ITO”) — w briefie: `autor` = prawdziwy temat pracy albo nic, bez wymyślonych tytułów i nazwisk spoza lektora.
- `renderuj.mjs` przy dużym obciążeniu (7 agentów + 2 Blendery) raz pominął scenę (s130) — `siatka.py` pada wtedy na pustym ffprobe; wyrenderuj tę jedną scenę jeszcze raz.
- Pomyłka lektora: „400 orkami” zamiast 14 (potwierdzone large-v3) → na ekranie bez liczby, w uwagach OPIS_I_TAGI. Lektor pominął sporo akapitów (dron Maalaea, Missisipi) — plan zawsze pod faktyczny tekst.
- **Miniatura orki najmniejszej (14.12, 676 kr, za 1. razem):** wzór Mikołaja („Worse than Orca?”, realistyczna orka z otwartą paszczą) + sprite z filmu (`feresa.png` na czerni) jako DWIE referencje
  na flow `2us31wJR9M3xnAcMy9bM`, `creative_edit_image` gpt-image-2.5-sunburst 16:9 1K high, „recreate the FIRST… blend in a little of the SECOND (rounder head, white lips band, cape, round scars)… no text”:
  **338 kr za wariant** przy 2 referencjach (szacunek pokazywał 675). Napis w PIL `orka_najmniejsza/grafiki/miniatura/napis.py` (Montserrat Black, „GORSZE” / „OD ” + czerwone „ORKI?”, z lewej na wysokości
  ciała jak na wzorze, miękki cień). Oddane 2 wersje: `davinci/ORKA_NAJMNIEJSZA_miniatura.jpg` (mniej krwi) i `_2.jpg`.
  **v2 (+676 kr, „bardziej jak inne miniaturki, mniej jak wzór, mniej krwi”):** ref 1 = tło v1 (`grafiki/miniatura/tlo_a.png`, układ i poza), ref 2 = nasza miniatura megalodona z zaczernionym
  napisem i nurkiem (`ref_styl_megalodon.png`, TYLKO technika rytu) → rycina biała kreska i kropki na czerni, bez krwi, orka w tym samym miejscu. Jasną bliznę między „OD” i „ORKI?” zamalowałem
  klonem skóry w PIL (`tlo_r1_cz.png`). Finał: `davinci/ORKA_NAJMNIEJSZA_miniatura.jpg` (+ `_2.jpg`); realistyczne v1 w `grafiki/miniatura/stara_realistyczna_*.jpg`.
  Na przyszłość: od razu robić rycinę (nasza miniatura jako technika), a wzór Mikołaja tylko jako układ — oszczędza jedną rundę.

## 28. Lekcje z filmu „polarny_zmiany” (21.12.2026) — trzy miejsca = trzy niedźwiedzie, „podrasowane” grafiki, 12 klipów, ok. 2,6 tys. kr (+580 próby reklamy)
- Dziewiętnasty long: `~/longi/polarny_zmiany/` (14:37 lektora + reklama v6b = 15:16, 150 scen, 7 agentów g1–g7 + g0 koordynatora + 2 agenty 3D + 2 zwiady klipów). FCPXML `zloz.py --bez-podgladu`.
  `sprawdz_k.py`: 0 problemów, 0 ODDECH. Skrypt v1 w Notion. Lektor pominął kilka akapitów (89 dni, Ulukhaktok, Miller 2024, narluga) i zmienił CTA — porównanie zdanie po zdaniu skryptu z transkryptem (difflib) wyłapało wszystko.
- **„Podrasuj animacje w ElevenLabs” = arkusze 2K + malowane tła:** gpt-image-2 z ref `s4dDMBeZNHRVfjj9vjsA`, `resolution 2K, quality medium` = **288 kr za arkusz 3:2** (2K high wyceniało 1584 — nie bierz), 6 niedźwiedzi w nowych pozach
  (`pz_chudy`, `pz_gruby`, `pz_obroza`, `pz_lezy`, `pz_je`, `pz_siedzi`), arkusz ludzi/obiektów (`pizzly`, `delfin_bialonosy`, `obroza`, `badacz_parka`, `badaczka_parka`, `satelita`) i ikon
  (`jagody`, `trawa_kepa`, `poroze`, `kosc`, `jajo`, `lemming`, `zajac`, `gniazdo`). **Tła 16:9 2K medium = 251 kr**: `tla/hudson.jpg`, `fiord.jpg`, `svalbard.jpg` (dopisane do `TloTg` + `GRUNT`
  960/950/980). Wszystko za 1. razem. Żuchwy (`_zuchwy.py`, kopia w `polarny_zmiany/`): `polarny`, `pz_gruby`, `pz_chudy`, `grizzly`, `pizzly`.
- **Rama filmu `src/silnik/pz.tsx`:** `Tryptyk` (trzy panele z tłami + niedźwiedzie, aktywny panel, czwarty „?”, wariant 'trzyma'), `MapaArktyki` (rzut azymutalny, presety widoków, czapa lodu
  z `lod` 0..1 — ląd `#335f73` vs morze ciemne, inaczej nie widać zatoki), `RokLodu` (pasek roku lód/bez lodu z płynną zmianą), `WalBoja` (martwy wal schematycznie, woda z maską wtapianą na boki),
  `RamkaKamery` (rogi + czerwona kropka nad klipami z obroży, bez tekstu), `Odznaka`. **Tryptyk ma `isolation: isolate`** — bez tego aktywny panel (zIndex 2) zakrywał napisy rysowane na wierzchu.
- **Klipy z kamer na obrożach (USGS, PD):** logo USGS i paski z datą są wypalone w KAŻDEJ klatce trzech filmów USGS → crop przed skalowaniem (2019–22: 1568x882 od (176,0); 2018: 1440x810 od (240,135);
  2014: 992x558 od (144,36)). Filmy uzupełniające Pagano 2024 mają wypalone ID i daty — odpadają. Zwiad natury: CC BY z YT (autor do opisu) + Pexels; zwykły YT zgłoszony Mikołajowi w OPIS_I_TAGI.
- **Whisper MLX znowu:** SIGTRAP → `pip install --force-reinstall --no-deps --no-cache-dir mlx mlx-metal` (0.33.0) + to samo `llvmlite numba`. **`python -m mlx_whisper` już nie działa → `python -m mlx_whisper.cli`.**
  Zgubił 54 s w akcie II (luka 161–215 s) i wstawił powtórkę — okno dotranskrybowane osobno (`--condition-on-previous-text False`) i wklejone w `slowa_all.json`.
- **zsh znowu:** `renderuj.mjs $IDS` = jeden argument → render 0 scen („Could not find composition s02 s03…”). Zawsze `set -- ${=IDS}; renderuj.mjs "$@"`.
- **Reklama głosem Mikołaja (prośba 21.12):** voice changer (demucs rozdziela lektora i muzykę, `eleven_voice_changer_v2` na głos „Mikołaj”, 297 kr) — „nie brzmi jak ja”, bo przenosi manierę
  starego lektora. TTS jego głosem (283 kr) ułożony frazami, a potem słowo po słowie (atempo 0,78–1,3) — „nie pasuje do tego, co się wyświetla” (napisy wchodzą na słowa). **Decyzja: Mikołaj nagrywa
  tekst reklamy sam** (skrypt w Notion „Skrypt — reklama Schwarzent „kanał pod klucz””, lokalnie `reklama/SKRYPT_REKLAMA_kanal_pod_klucz.md`), a my dopasowujemy animacje napisów reklamy pod nagranie.
  Pliki prób: `reklama/mikolaj/` (demucs: `sep/htdemucs/oryginal/no_vocals.wav` = sama muzyka reklamy — przyda się do nowej wersji).
- **Reklama z głosem Mikołaja (21.12.2026):** `~/longi/reklama/REKLAMA_kanal_pod_klucz_uniwersalna_v7_mikolaj.mp4` (34,77 s). Mikołaj nagrał tekst sam,
  a obraz v6b dopasowano do nagrania (`reklama/mikolaj/dopas/plan.py` + `renderuj.py`). Animacje grają 1:1, a zmieniają się tylko spokojne odcinki między nimi:
  klatki są rozkładane równo i mieszane, a podkład demucs `no_vocals` jest cięty w tych samych miejscach z przenikaniem 40 ms.
  Kotwicami są wejścia fraz z energii głosu, nie czasy z Whispera (te odjeżdżają o 0,15–0,3 s). Pierwszy long z v7: polarny_zmiany.

## 29. Lekcje z filmu „tygrys_epoka” (22–23.12.2026) — tygrys kontra 13 zwierząt epoki lodowcowej: 84 ujęcia 3D + prawdziwe klipy, 1011 kr
- Dwudziesty long: `~/longi/tygrys_epoka/`. Zamówienie Mikołaja: zwierzęta i walki w 3D (Blender), opis tygrysa na prawdziwych klipach, bez krwi, bez sztywnych modeli, bez podglądów, oddanie jako FCPXML.
- **PAMIĘĆ — LAPTOP PADŁ (22.12, 23:42):** 3–4 Blendery + ffmpeg zwiadowców + Safari = 21 plików wymiany, watchdog, kernel panic. To nie było uśpienie. **Jeden ciężki proces naraz**, zawsze przez
  `3d/ciezko.sh` (blokada + sprawdzenie pamięci); agenci nie kodują filmów w trakcie renderu. Limit równoległości przez `jobs` w `$(...)` w zsh NIE działa.
  Mac ma nie spać, a ekran ma gasnąć: `nohup caffeinate -i -s &` (nigdy `-d`), klapa otwarta. Ładowarka 30 W nie nadąża za renderem, dlatego `kolejka.sh` robi pauzę poniżej 22% baterii.
- **Silnik 3D zwierząt (`tygrys_epoka/3d/`):** `gatunki.py` + `ksztalty.py` + `buduj.py` (baza CC BY → wspólny szkielet → kształt gatunku → futro) → `assets/*.blend`; `ruch.py` (chód, IK, łapy na celu, patrzenie),
  `scena.py` + `krainy.py` (krajobraz z HDRI Poly Haven), `ujecia.py` (choreografia), `render3d.py` (najpierw wypiek pozy całego ujęcia, potem render), `kolejka.sh` (wznawialna), `ark.sh` (arkusz 3 klatek na ujęcie),
  `gesty.py` (n klatek jednego ujęcia, do oceny ruchu), `ruch_test.sh` (szukanie szarpnięć bez renderu, 30 s na 84 ujęcia).
- **Szarpnięcia:** kolano strzela, gdy noga jest prawie prosta → miękkie ograniczenie w IK (od 90% długości). Łokieć przeskakuje → biegun w dół i na zewnątrz + wygładzenie rąk w wypieku (sigma 1,7 klatki).
- **Walka kotów:** klincz „głowa za głową” wygląda sztywno i chowa pysk przeciwnika. Dobrze wygląda `boks()`: oba na tylnych łapach, na przemian biją przednimi, odstęp pulsuje, pyski widoczne.
- **Kadry:** poroże, rogi i ogony ucinało w połowie ujęć, więc `FR` (wysokość kadru z porożem) trzymaj osobno od wysokości zwierzęcia. HDRI obejrzyj dookoła przed wyborem obrotu (w `goegap` stoi chata przy 240/300,
  w `monks_forest` jest biała plama kwiatów przy 120, czysto przy 75).
- **EEVEE: 6 próbek = 12 próbek na oko**, a render o ok. 40% szybszy (ok. 0,7–1 s na klatkę 1080p na M2).
- **Napisy osobno od obrazu:** `src/tygrys_epoka/index.tsx` (dane z `nakladki.json`) → ProRes 4444 z alfą (`nakladki.mjs`), a `skladaj.py` skleja klip / klatki 3D + napis przez ffmpeg.
  Poprawka napisu nie wymaga renderu 3D, a mały `public_r/` nie kopiuje całego `public/`. JPEG z Blendera to bt601 pełny zakres: przeliczaj na bt709 tv, inaczej kolory uciekają.
- **Atrybucja modeli:** autor i pełny link siedzą w samym GLB (`asset.extras`). Czytaj stamtąd, bo ręczna lista zgubiła hienę. W opisie tylko modele naprawdę użyte (limit opisu YT to 5000 znaków).
- `rozwiaz.py` ma teraz pole `ostro: true` (cięcie dokładnie na słowie). Źródła scen filmu „polarny_zmiany” są w `polarny_zmiany/src_archiwum`.
- **Przebieg (23.12):** render 84 ujęć (14 200 klatek 1080p) trwał ok. 4 h, sklejanie 149 scen ok. 10 min, `zloz.py` 14 s. Najpierw nakładki, na końcu plansze (biorą `public_r/karty` z gotowych klatek).
  Kontrola: `3d/przeglad.py` (arkusz gotowych ujęć) i `arkusz_scen.py` (arkusze wszystkich scen + format). W ffmpeg pisz `-ss 0.5`, bo `.5` wywala błąd. Plansze z Remotion też przeliczaj na bt709.
  Klatki w `3d/klatki` zostają do akceptacji filmu, bo poprawka napisu idzie wtedy bez renderu 3D. Źródła scen: `tygrys_epoka/src_archiwum`.
- **Motion graphics na klipach i 3D (prośba Mikołaja 23.12: „dodaj fajne motion graphics na te klipy czyste i na 3D, że rok jakiś albo miejsce”).** Pierwsza wersja miała ok. 60 czystych ujęć i to było za mało.
  Standard na kolejne longi: prawie każde ujęcie ma grafikę, czyste zostaje ok. 10 na film (zbliżenia oczu, pytanie do widza). Komponenty: `src/tygrys_epoka/mg.tsx` (kopia w `tygrys_epoka/src_archiwum`):
  `Kula` (obracający się globus, kraj na żółto, pinezka, miejsce + rok), `Czas` (licznik lat + oś do „DZIŚ”, też przedział i przekreślona stara data), `Vs` (pasek wagi u góry od starcia do werdyktu), `Wymiar`, `Cel`,
  `Dystans`, `Kropki`, `Wykres`, `Zakres`, `Lz` (ptaszek/krzyżyk). Dane w `plan.py` (`DODAJ`/`ZAMIEN`). Zanim renderujesz: `nakladki.mjs --stop <id>` + `podglad_nak.py` (arkusz na czystym obrazie). Napisy lubią wchodzić na głowy zwierząt.
  Render 106 nakładek ok. 11 min, 0 kr. Gdy lektor podał złą liczbę (370, 190 kg), grafika nie może jej przeczyć wprost: daj „350+ KG” albo „2× LŻEJSZA”.
- **Przeróbka 3D i napisów (24–25.12, uwaga Mikołaja: „wygląda zbyt ai slopowo”).** Szczegóły i kod: `tygrys_epoka/PRZEROBKA_3D.md`. Na kolejne longi: nazwy zwierząt z wagą małe w lewym górnym rogu, podczas walki zero UI i pasków życia, zwycięzca na pomarańczowo; zwierzęta w walce nie mogą się przenikać ani mieć krzywych łap; modele robić według zdjęć i rekonstrukcji z sieci.
  Nie kasować klipów źródłowych przed akceptacją filmu (bez nich stare napisy na prawdziwych klipach są nie do zmiany). Długi render: jeden `caffeinate -ims` na całą kolejkę, jeden Blender naraz.
