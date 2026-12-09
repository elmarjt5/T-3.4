# Ülesanne 5. Meeste ja naiste loendamine isikukoodi järgi.

n = int(input("Mitu isikukoodi sisestad? "))
mehed = 0
naised = 0

for i in range(n):
    kood = input("Sisesta 11-kohaline isikukood: ")

    if len(kood) == 11 and kood.isdigit():
        esimene = int(kood[0])

        if esimene >= 1 and esimene <= 6:
            if esimene % 2 == 1:
                mehed += 1
            else:
                naised += 1
        else:
            print("Vale isikukoodi algus!")
    else:
        print("Isikukood peab koosnema 11 numbrist!")

print("Mehi on", mehed)
print("Naisi on", naised)