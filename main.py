import csv

class Kun:
    def init(self, sana, harorat):
        self.sana = sana
        self.harorat = float(harorat)

kunlar = []

# CSV fayldan ma'lumotlarni o'qish
with open("ob_havo.csv", "r", encoding="utf-8") as fayl:
    oqish = csv.DictReader(fayl)

    for qator in oqish:
        kun = Kun(qator["sana"], qator["harorat"])
        kunlar.append(kun)

# Eng issiq va sovuq kun
issiq = max(kunlar, key=lambda x: x.harorat)
sovuq = min(kunlar, key=lambda x: x.harorat)

print("OB-HAVO TAHLILI")
print("----------------------")

print("Eng issiq kun:", issiq.sana)
print("Harorati:", issiq.harorat, "°C")

print("Eng sovuq kun:", sovuq.sana)
print("Harorati:", sovuq.harorat, "°C")

# Oylik o'rtacha harorat
oylar = {}

for kun in kunlar:
    oy = kun.sana[:7]

    if oy not in oylar:
        oylar[oy] = []

    oylar[oy].append(kun.harorat)

print("\nOylik o'rtacha harorat:")

for oy, haroratlar in oylar.items():
    ortacha = sum(haroratlar) / len(haroratlar)
    print(oy, ":", round(ortacha, 1), "°C")
