import sys
from pathlib import Path

if len(sys.argv) > 1:
    fail = sys.argv[1]
else:
    fail = Path(__file__).with_name("visits.csv")

parim_paev = ""
parim_arv = -1

with open(fail, encoding="utf-8-sig") as f:
    for rida in f:
        osad = rida.strip().replace(";", ",").split(",")
        if len(osad) < 2 or not osad[1].isdigit():
            continue
        if int(osad[1]) > parim_arv:
            parim_paev = osad[0]
            parim_arv = int(osad[1])

print(f"Kõige rohkem külastajaid oli {parim_paev}: {parim_arv}")
