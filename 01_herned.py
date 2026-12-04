pikkus = int(input("Mis on ühe peenra pikkus cm? "))
peenrad = int(input("Mitu peenart on? "))
pakis = int(input("Kui palju herneid on pakis? "))

herned = pikkus // 5 * 2 * peenrad
pakid = herned / pakis

print(f"{peenrad}-le {pikkus} cm pikkusele peenrale kulub {herned} hernest.")
print(f"Selle jaoks on vaja {round(pakid, 2)} pakki herneid.")
