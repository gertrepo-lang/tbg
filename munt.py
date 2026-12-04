from random import choice

valik = input("Kas valid kulli või kirja? ").strip().lower()
while valik not in ("kull", "kiri"):
    valik = input("Kirjuta 'kull' või 'kiri': ").strip().lower()

tulemus = choice(["kull", "kiri"])

if valik == tulemus:
    print(f"Mündiviske võitis {tulemus}. Sa arvasid õigesti :)")
else:
    print(f"Mündiviske võitis {tulemus}. Sa arvasid valesti :(")
