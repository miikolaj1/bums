#!/usr/bin/env python3
"""
BLYSKI — szuka POJEDYNCZYCH klatek wypalonych albo czarnych.
Uzycie: blyski.py <projekt>            (albo blyski.py <plik.mp4>)

PO CO TO JEST (keanu, 14.09):
W materiale z japonskiej premiery siedzialy DWIE klatki z blyskiem flesza,
z przeplotem, jasniejsze o 1,49x i 1,30x od reszty ujecia. Nie zobaczyl ich
NIKT z dotychczasowych kontroli:
  — qa.py mierzy SREDNIA ruchu i nasycenia W UJECIU, wiec jedna klatka na
    czterdziesci znika w sredniej;
  — arkusz stykow bierze 4 klatki z ujecia, wiec trafia w taka klatke
    z prawdopodobienstwem kilku procent (trafil raz, przypadkiem);
  — bramka jasnosci zwiadu patrzy na pierwsza, srodkowa i ostatnia klatke.
Ta sama rodzina bledu co czarna klatka w dym_02 i biala w gazeta_01, tylko
krotsza — i dlatego niewidoczna dla wszystkiego, co usrednia.

DEFINICJA BLYSKU: klatka rozni sie od OBU sasiadow W TE SAMA STRONE.
Samo odstawanie od mediany otoczenia nie wystarcza — przy KAZDYM cieciu dwie
sasiadujace klatki odstaja od siebie nawzajem i daja falszywy alarm.
"""
import os
import statistics as st
import subprocess
import sys

W, H = 64, 114
PROG_GORA = 1.20
PROG_DOL = 0.80


def jasnosci(film):
    p = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", film, "-an",
         "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
        capture_output=True)
    b, k = p.stdout, W * H
    return [sum(b[i * k:(i + 1) * k]) / k for i in range(len(b) // k)]


def main():
    a = sys.argv[1]
    film = a if a.endswith(".mp4") else os.path.expanduser(
        f"~/shorty/projekty/{a}/PODGLAD.mp4")
    j = jasnosci(film)
    if len(j) < 5:
        sys.exit("za krotki material")

    zle = []
    for i in range(1, len(j) - 1):
        poprz, ta, nast = j[i - 1], j[i], j[i + 1]
        if not poprz or not nast:
            continue
        # W TE SAMA STRONE od obu sasiadow — inaczej lapiemy kazde ciecie.
        if ta > poprz * PROG_GORA and ta > nast * PROG_GORA:
            zle.append((i, ta, max(ta / poprz, ta / nast), "WYPALONA"))
        elif ta < poprz * PROG_DOL and ta < nast * PROG_DOL:
            zle.append((i, ta, min(ta / poprz, ta / nast), "CZARNA"))

    print(f"{os.path.basename(film):<16} klatek {len(j)} ({len(j)/30:.2f}s) | "
          f"blyskow {len(zle)}")
    for i, v, r, co in zle:
        print(f"    {co} klatka {i} (t={i/30:.2f}s) jasnosc {v:.1f}, {r:.2f}x sasiadow")


if __name__ == "__main__":
    main()
