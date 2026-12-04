from random import *

arv = int(input("Sisesta täringute arv: "))
summa = 0

for i in range(arv):
    tulemus = randint(1, 6)
    print(tulemus)
    summa += tulemus

print("Täringute summa on:", summa)
