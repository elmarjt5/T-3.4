# Ülesanne 4. Kehamassiindeksi arvutamine.

o = int(input("Mitme inimese KMI arvutame? "))

for i in range(o):
    kaal = float(input("Sisesta kaal kilogrammides: "))
    pikkus = float(input("Sisesta pikkus meetrites: "))
    vanus = int(input("Sisesta vanus: "))

    if kaal > 0 and pikkus > 0 and vanus > 0:
        kmi = kaal / (pikkus * pikkus)
        print("Sinu KMI on", round(kmi, 2))

        if vanus < 18:
            print("Alla 18-aastastel hinnatakse KMI-d vanuse ja soo järgi.")
        elif kmi < 18.5:
            print("KMI järgi oled alakaalus.")
        elif kmi < 25:
            print("KMI järgi oled normaalkaalus.")
        elif kmi < 30:
            print("KMI järgi oled ülekaalus.")
        else:
            print("KMI jääb rasvumise vahemikku.")
    else:
        print("Sisestatud andmed on vigased.")