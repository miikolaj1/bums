#!/usr/bin/env python3
"""
CISZA — sklada lektora metoda PRZEKLADANKI, tak jak Mikolaj robi to w montazu.

    python3 cisza.py <projekt> [nachodzenie_s] [tempo] [prog_dB]

METODA (z osi czasu Mikolaja, dwie sciezki audio, klipy na przemian):
Lektor jest ciety na kawalki na granicach ciszy, a potem kawalki NACHODZA NA
SIEBIE — koniec jednego zdania wchodzi na poczatek nastepnego. W montazu wymaga
to dwoch sciezek, bo na jednej nie da sie nalozyc dwoch klipow. Tutaj robi to
acrossfade.

Czym to sie rozni od pierwszej wersji tego skryptu (i dlaczego tamta brzmiala
jak sieczka): tamta zostawiala miedzy zdaniami krotka cisze i sklejala na styk.
Kazde zlaczenie bylo wtedy twardym cieciem z mikropauza. Tu pauzy nie ma wcale,
a przejscie jest wygladzone przenikaniem — dlatego "leci plynnie".

TEMPO: glos Chrisa mowi sam z siebie szybciej niz lektor w Twoich filmach
(19,8 wobec 16,2 znaku na sekunde po cieciu). Parametr 'tempo' ponizej 1,0
spowalnia mowe bez zmiany wysokosci glosu — 0,94 to okolo szesc procent wolniej.

Wejscie:  projekty/<projekt>/glos_oryginal.wav (albo glos.wav przy pierwszym uruchomieniu)
Wyjscie:  glos.wav
"""
import os, re, subprocess, sys

BAZA = os.path.expanduser("~/shorty/projekty")
NACHODZENIE = 0.06       # tyle wystarcza, zeby zlaczenie bylo niesłyszalne
TEMPO = 1.0              # NIE spowalniamy: surowy glos ma 15,4 zn/s, Twoje filmy 16,2
PROG_DB = -30.0
MIN_CISZA = 0.15         # pauzy na przecinkach w srodku zdan tez trzeba przyciac
MARGINES = 0.03          # zapas przy cieciu, zeby nie obcinac koncowek wyrazow
LIMIT_PAUZY = 0.17       # po nachodzeniu zostaje ~0,12 s — w Twoim przedziale


def dlugosc(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip())


def znajdz_ciszej(p, prog_db, min_cisza):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p,
                        "-af", f"silencedetect=noise={prog_db}dB:d={min_cisza}",
                        "-f", "null", "-"], capture_output=True, text=True)
    zacz = [float(x) for x in re.findall(r"silence_start:\s*(-?[\d.]+)", r.stderr)]
    konc = [float(x) for x in re.findall(r"silence_end:\s*([\d.]+)", r.stderr)]
    return list(zip(zacz, konc + [None] * (len(zacz) - len(konc))))


def kawalki_mowy(cisze, calosc, limit_pauzy):
    """
    Fragmenty mowy WRAZ Z krotka pauza na koncu — to one beda na siebie nachodzic.

    Pauzy NIE sa kasowane, tylko ograniczane. Pierwsza wersja wycinala je do zera
    i z czterdziestu sekund robilo sie trzydziesci, czyli 20,4 znaku na sekunde
    przy Twoich 16,2. Tymczasem surowy glos ma 15,4 — Twoje ciecie prawie nie
    zmienia tempa, bo sklejasz osobne rendery, a nie sciskasz jeden.

    Po przenikaniu efektywna pauza wychodzi (limit - nachodzenie), wiec przy
    limicie 0,14 s i nachodzeniu 0,06 s dostajemy 0,08 s — Twoja mediana.
    """
    out, kursor = [], 0.0
    for s, e in cisze:
        koniec_ciszy = e if e is not None else calosc
        if s > kursor:
            ogon = min(limit_pauzy, koniec_ciszy - s)
            out.append((max(0.0, kursor - MARGINES), min(calosc, s + ogon)))
        kursor = koniec_ciszy
    if kursor < calosc:
        out.append((max(0.0, kursor - MARGINES), calosc))
    return [(a, b) for a, b in out if b - a > 0.12]


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    nazwa = sys.argv[1]
    nach = float(sys.argv[2]) if len(sys.argv) > 2 else NACHODZENIE
    tempo = float(sys.argv[3]) if len(sys.argv) > 3 else TEMPO
    prog = float(sys.argv[4]) if len(sys.argv) > 4 else PROG_DB

    kat = os.path.join(BAZA, nazwa)
    glos = os.path.join(kat, "glos.wav")
    oryginal = os.path.join(kat, "glos_oryginal.wav")
    if not os.path.exists(oryginal):
        if not os.path.exists(glos):
            raise SystemExit(f"brak {glos}")
        subprocess.run(["cp", glos, oryginal], check=True)

    calosc = dlugosc(oryginal)
    cisze = znajdz_ciszej(oryginal, prog, MIN_CISZA)
    kawalki = kawalki_mowy(cisze, calosc, LIMIT_PAUZY)
    if len(kawalki) < 2:
        raise SystemExit("nie znalazlem na czym ciac — sprobuj innego progu dB")

    # Lancuch przenikan: [a0] x [a1] -> [x1], [x1] x [a2] -> [x2], ...
    f = "".join(f"[0:a]atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS[k{i}];"
                for i, (a, b) in enumerate(kawalki))
    biezacy = "[k0]"
    for i in range(1, len(kawalki)):
        wyj = f"[x{i}]"
        f += f"{biezacy}[k{i}]acrossfade=d={nach:.3f}:c1=tri:c2=tri{wyj};"
        biezacy = wyj
    if abs(tempo - 1.0) > 0.001:
        f += f"{biezacy}atempo={tempo:.3f}[out]"
    else:
        f = f.rstrip(";").replace(biezacy, "[out]", 1) if False else f + f"{biezacy}anull[out]"

    tmp = os.path.join(kat, "_ciety.wav")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", oryginal,
                        "-filter_complex", f, "-map", "[out]",
                        "-ar", "48000", "-ac", "1", tmp], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(tmp):
        raise SystemExit(f"ffmpeg nie zlozyl audio:\n{r.stderr[-500:]}")

    os.replace(tmp, glos)
    nowa = dlugosc(glos)
    print(f"kawalkow mowy: {len(kawalki)}, nachodzenie {nach*1000:.0f} ms, tempo {tempo}")
    print(f"{calosc:.2f}s -> {nowa:.2f}s")
    print(f"oryginal: {oryginal}")


if __name__ == "__main__":
    main()
