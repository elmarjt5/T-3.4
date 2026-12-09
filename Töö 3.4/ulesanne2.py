# Ülesanne 2. Mitu sõpra pääseb restorani?

t = int(input("Mitu sõpra tuli restorani? "))
loendur = 0

for i in range(t):
    vanus = int(input("Sisesta sõbra vanus: "))

    if vanus > 16:
        loendur += 1

print("Restorani pääseb", loendur, "sõpra.")