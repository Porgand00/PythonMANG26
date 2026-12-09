# Viga valed jutumargid Parandus panin oiged
print("*** Arvu numbrid ***")
print()

while True:
    try:
        # Viga sulg puudu Parandus lisasin sulu
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    # Viga koolon puudu Parandus lisasin kooloni
    except ValueError:
        print("See ei ole täisarv")

# Viga uks vordusmark Parandus panin kaks
if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    # Viga kaks vordusmarki Parandus panin uhe
    summa = 0
    suurim = 0  # Lisaulesanne suurima numbri muutuja
    b = arv

    while b > 0:
        number = b % 10
        # Viga valed margid Parandus panin plussi ette
        summa += number
        kogus += 1

        # Lisaulesanne leian suurima numbri
        if number > suurim:
            suurim = number

        # Viga vale taane Parandus nihutasin sisse
        b = b // 10

    # Viga koma puudu Parandus lisasin koma
    print("Arvus on", kogus, "numbrit")
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)  # Lisaulesanne naitan suurimat numbrit