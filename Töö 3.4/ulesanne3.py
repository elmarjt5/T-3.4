# Ülesanne 3. Poiste, tüdrukute ja tubade arv.

x = int(input("Mitu inimest on võistkonnas? "))
poisid = 0
tudrukud = 0

for i in range(x):
    sugu = input("Sisesta P (poiss) või T (tüdruk): ")

    if sugu == "P":
        poisid += 1
    elif sugu == "T":
        tudrukud += 1
    else:
        print("Vale sisend!")

# Ühes toas elab kuni kolm inimest.
# Poisid ja tüdrukud elavad eraldi tubades.
toad_p = poisid // 3
if poisid % 3 != 0:
    toad_p += 1

toad_t = tudrukud // 3
if tudrukud % 3 != 0:
    toad_t += 1

print("Poisse on", poisid)
print("Tüdrukuid on", tudrukud)
print("Tube tuleb broneerida", toad_p + toad_t)