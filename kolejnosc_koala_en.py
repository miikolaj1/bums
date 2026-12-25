#!/usr/bin/env python3
"""KOLEJNOSC (koala_en) — angielska wersja, kanal ZOOUSA.

Tytul: "the koala is not hugging that tree"

Ten sam material obrazowy co `koala` (kanal zoo, polski), przelozony
skrypt, lektor ElevenLabs "Loyal" (mI8xLTBNjMXAf31I4xlB), inna kolejnosc
ujec, czesc ujec odbita poziomo. Ustalenia faktograficzne bez zmian —
angielski skrypt nie wnosi ani jednego twierdzenia, ktorego nie ma
w polskim.

LEKTOR: 25,47 s po polsku -> 27,64 s po angielsku.
UJECIA: 18 -> 18, z tego 8 w lustrze.

## KOMPROMIS

Jedyny film w tej serii BEZ ANI JEDNEJ POWTORKI: dziewietnascie klipow
na osiemnascie ujec. `k04_zvy_trunk_fork` zostaje nieuzyty — w polskiej
wersji otwieral film, tu ustepuje miejsca ujeciu przytulonego pnia,
bo angielski hook mowi wprost "does not hug a tree".

## POWTORKI IDA W LUSTRZE

Gdy klipow jest mniej niz ujec, drugie uzycie tego samego materialu
wchodzi ODBITE. Powtorka przestaje sie wtedy czytac jak powtorka, a
montaz.py i tak bierze wycinek z innego miejsca klipu. Bez lustra te
same dwa kadry widac na arkuszu obecnosci od razu.

## GDZIE SIE ZATRZYMUJE

Film idzie do ~/Movies/NAPISY/zoousa/. NIE DOTYKAM BRAMKI — `OK:`
zostaje Mikolajowi (ZASADY, "gdzie sie konczy moja robota").
"""
import json, os, sys

sys.path.insert(0, "/Users/mikolajgola/shorty")
from sklej import segmenty_mowy, PRZERWA, PRZERWA_WEW

KAT = os.path.expanduser("~/shorty/projekty/koala_en")
KL_EN = os.path.join(KAT, "klipy")                                  # odbite lustrzanie
KL_PL = os.path.expanduser("~/shorty/projekty/koala/klipy")        # oryginalna orientacja

SKRYPT = [
 ('A koala does not hug a tree out of affection.',
     ['k02_zvy_trunk_hug_LUSTRO_SAT.mp4', 'k08_fgq_head.mp4']),
 ('In the worst heat it climbs down from the eucalyptus it feeds on and moves to an acacia it cannot eat.',
     ['k14_p0f_eat_leaf_face.mp4', 'k13_p0f_head_leaves_LUSTRO_SAT.mp4', 'k05_zvy_trunk_climb_LUSTRO_SAT.mp4', 'koala_idzie_po_ziemi_1.mp4']),
 ('Thermal imaging showed why.',
     ['k19_p0f_bark_trunk.mp4']),
 ('An acacia trunk can be almost nine degrees cooler than the air.',
     ['k20_p0f_trunk_lake_LUSTRO_SAT.mp4', 'k18_p0f_canopy_LUSTRO.mp4']),
 ('The koala spreads out on it and gives away two thirds of the heat it has to lose through touch alone.',
     ['koala_pien_przywarta_1_LUSTRO.mp4', 'k01_zvy_sprawl_branch.mp4', 'koala_policzek_na_korze_LUSTRO.mp4']),
 ('This is not hugging. It is air conditioning.',
     ['koala_pien_przywarta_2_SAT.mp4']),
 ('And the twenty hours of sleep everyone repeats is not true.',
     ['k16_p0f_paw_reach.mp4', 'k12_p0f_trunk_peer_SAT.mp4']),
 ('In the wild it was measured at fourteen and a half.',
     ['koala_rozlana_na_galezi_SAT.mp4', 'koala_wylizuje_przedramie.mp4']),
 ('Subscribe if you thought it was just lying there.',
     ['koala_idzie_po_ziemi_2_LUSTRO_SAT.mp4']),
]


def czas_zdania(nr):
    f = os.path.join(KAT, "zdania", f"z{nr:02d}.mp3")
    sg = segmenty_mowy(f, -50.0)
    return sum(b - a for a, b in sg) + PRZERWA_WEW * (len(sg) - 1) + PRZERWA


def znajdz(nazwa):
    for kat in (KL_EN, KL_PL):
        p = os.path.join(kat, nazwa)
        if os.path.exists(p):
            return p
    return None


seg, uz, brak = [], [], []
for i, (t, pl) in enumerate(SKRYPT, 1):
    s = []
    for p in pl:
        f = znajdz(p)
        if f:
            s.append(f); uz.append(p)
        else:
            brak.append(f"[{i}] {p}")
    seg.append({"nr": i, "tekst": t, "klipy": s, "sek": round(czas_zdania(i), 2),
                "ujec": max(1, len(s))})

json.dump({"nazwa": "koala_en", "kanal": "zoousa",
           "tytul": "the koala is not hugging that tree",
           "segmenty": seg},
          open(os.path.join(KAT, "rejestr.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

lustro = sum(1 for p in uz if "_LUSTRO" in p)
print(f"koala_en  ujec: {len(uz)}, unikalnych plikow: {len(set(uz))}, "
      f"w lustrze: {lustro}, lektor {sum(x['sek'] for x in seg):.2f}s")
if brak:
    print("BRAK:"); [print("  " + b) for b in brak]
