#!/usr/bin/env python3
"""
OBSERWATOR USEME — sprawdza nowe zlecenia i powiadamia o tych, ktore pasuja.

    python3 obserwator.py            # jedno sprawdzenie
    python3 obserwator.py --lista    # pokaz, co juz widziane
    python3 obserwator.py --reset    # wyczysc pamiec (nastepny przebieg zglosi wszystko)

DLACZEGO PRZEZ CHROME, A NIE CURLEM
-----------------------------------
Useme stoi za Cloudflare. Kazde zapytanie spoza prawdziwej przegladarki dostaje
403 i strone „Just a moment..." — dotyczy to tez wszystkich adresow RSS, ktore
sprawdzalem (zadnego nie ma). Nie da sie tego obejsc naglowkami i nie warto
probowac. Dlatego skrypt steruje Chromem, ktory ma juz przejsta weryfikacje.

WYMAGANE RAZ, RECZNIE
---------------------
W Chrome: Widok > Dla programistow > Zezwalaj na JavaScript z Apple Events.
Bez tego Chrome odmawia wykonania kodu i skrypt to zglosi.

Strona otwiera sie w TLE, w osobnej karcie — nie zabiera focusu.
"""
import json, os, subprocess, sys, time

KAT = os.path.expanduser("~/useme_obserwator")
PAMIEC = f"{KAT}/widziane.json"
URL = "https://useme.com/pl/jobs/category/multimedia,36/video,106/"

# Zlecenie typu „mam material i lektora, zloz to" — czyli to, co robi pipeline.
SZUKANE = ["montaż", "montaz", "edycja", "voiceover", "lektor", "napisy",
           "shorts", "tiktok", "reels", "youtube", "podcast", "timeline"]
# Wszystko, co wymaga wyjscia z kamera albo stania przed nia.
ODRZUCANE = ["ugc", "przed kamerą", "przed kamera", "operator", "sesja zdjęciowa",
             "sesja zdjeciowa", "plan zdjęciowy", "plan zdjeciowy", "własnego psa",
             "wlasnego psa", "nagrywania krótkich", "nagrywania krotkich",
             "twórca ugc", "tworca ugc", "kreator", "wystąp", "wystap",
             "do kamerki", "aktor", "lektorka do nagrania"]

# JavaScript trzymany w OSOBNYM PLIKU, a nie wklejany w AppleScript.
# Powod: kod idzie przez dwie warstwy cytowania (Python -> AppleScript -> Chrome)
# i kazdy cudzyslow w selektorze wysadza parser AppleScriptu. Zapis do pliku
# i `read POSIX file` omija problem calkowicie.
JS_PLIK = f"{KAT}/pobierz.js"
JS = """(async () => {
  window.scrollTo(0, document.body.scrollHeight);
  await new Promise(r => setTimeout(r, 2000));
  return JSON.stringify([...document.querySelectorAll('article')].map(a => {
    const t = a.querySelector('a[href*="/jobs/"]');
    if (!t) return null;
    const m = t.getAttribute('href').match(/,(\\d+)\\/$/);
    return m ? {id:+m[1], tytul:t.innerText.trim(), link:t.href,
                txt:a.innerText.replace(/\\s+/g,' ').slice(0,500)} : null;
  }).filter(Boolean));
})()"""


def chrome(skrypt):
    r = subprocess.run(["osascript", "-e", skrypt], capture_output=True, text=True)
    if r.returncode:
        b = r.stderr.strip()
        if "turned off" in b:
            sys.exit("Chrome blokuje JavaScript z Apple Events.\n"
                     "Wlacz raz: Widok > Dla programistow > "
                     "Zezwalaj na JavaScript z Apple Events.")
        sys.exit(f"Chrome: {b}")
    return r.stdout.strip()


def pobierz():
    """Otwiera/odswieza karte w tle i zwraca liste ofert."""
    chrome(f'''
      tell application "Google Chrome"
        set znaleziona to false
        repeat with w in windows
          repeat with t in tabs of w
            if URL of t starts with "{URL}" then
              set znaleziona to true
              tell t to reload
              exit repeat
            end if
          end repeat
        end repeat
        if not znaleziona then
          tell front window to make new tab at end of tabs with properties {{URL:"{URL}"}}
        end if
      end tell''')
    time.sleep(7)                      # Cloudflare + doladowanie listy
    os.makedirs(KAT, exist_ok=True)
    open(JS_PLIK, "w", encoding="utf-8").write(JS)
    for _ in range(3):
        sur = chrome(f'''
          set kod to read POSIX file "{JS_PLIK}" as «class utf8»
          tell application "Google Chrome"
            repeat with w in windows
              repeat with t in tabs of w
                if URL of t starts with "{URL}" then
                  return execute t javascript kod
                end if
              end repeat
            end repeat
          end tell''')
        if sur and sur.startswith("["):
            return json.loads(sur)
        time.sleep(4)
    sys.exit("Nie udalo sie odczytac listy — sprawdz, czy karta Useme sie zaladowala.")


def pasuje(o):
    t = (o["tytul"] + " " + o["txt"]).lower()
    if any(x in t for x in ODRZUCANE):
        return False
    return any(x in t for x in SZUKANE)


def powiadom(o):
    tyt = o["tytul"].replace('"', "'")[:90]
    subprocess.run(["osascript", "-e",
                    f'display notification "{tyt}" with title "Useme — nowe zlecenie" '
                    f'sound name "Glass"'])


def main():
    os.makedirs(KAT, exist_ok=True)
    widziane = set(json.load(open(PAMIEC))) if os.path.exists(PAMIEC) else set()

    if "--lista" in sys.argv:
        print(f"w pamieci: {len(widziane)} ofert"); return
    if "--reset" in sys.argv:
        os.path.exists(PAMIEC) and os.remove(PAMIEC)
        print("pamiec wyczyszczona"); return

    oferty = pobierz()
    nowe = [o for o in oferty if o["id"] not in widziane]
    trafione = [o for o in nowe if pasuje(o)]

    for o in trafione:
        print(f"\n>>> {o['tytul']}\n    {o['link']}")
        powiadom(o)

    json.dump(sorted(widziane | {o["id"] for o in oferty}), open(PAMIEC, "w"))
    print(f"\nsprawdzone: {len(oferty)}   nowych: {len(nowe)}   "
          f"pasujacych: {len(trafione)}   w pamieci: {len(widziane | {o['id'] for o in oferty})}")


if __name__ == "__main__":
    main()
