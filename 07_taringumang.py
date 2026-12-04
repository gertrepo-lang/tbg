from random import randint

TYHI = "|       |"
VASAK = "| *     |"
KESK = "|   *   |"
PAREM = "|     * |"
KAKS = "| *   * |"

NAOD = {
    1: [TYHI, KESK, TYHI],
    2: [TYHI, KAKS, TYHI],
    3: [VASAK, KESK, PAREM],
    4: [KAKS, TYHI, KAKS],
    5: [KAKS, KESK, KAKS],
    6: [KAKS, KAKS, KAKS],
}

a = randint(1, 6)
b = randint(1, 6)
serv = "+-------+"

print(serv, serv)
for i in range(3):
    lopp = f" = {a + b}" if i == 1 else ""
    print(NAOD[a][i], NAOD[b][i] + lopp)
print(serv, serv)
