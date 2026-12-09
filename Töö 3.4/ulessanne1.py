
# Ülesanne 1. Kujundite kuvamine kõrvuti.

n = int(input("Mitu kujundit soovid (1-9)? "))

if n >= 1 and n <= 9:
    for rida in range(1, 6):
        if rida == 1:
            print(" ^   " * n)
        elif rida == 2:
            print("/ /  " * n)
        elif rida == 3:
            print("\\ \\  " * n)
        elif rida == 4:
            print(" / / " * n)
        else:
            print(" __  " * n)
else:
    print("Sisesta arv vahemikus 1 kuni 9.")