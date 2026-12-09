
import random
import time #aeg

valikud = ["🍑", "🥝", "🍉", "🥥", "🍋", "🍐" ] #valikud
rida = [] 
tase = 0

while True:
    uus = random.choice(valikud)
    rida.append(uus)
    
    print("Jäta meelde:", " ".join(rida))
    time.sleep(3) #aeg
    print("\n" * 40)
    
    vastus = input("Sisesta õiges järjekorras puuviljad või peata programm sõnaga stop: ")

    if vastus.lower() == "stop":
        print("Lõppetasid mängu.")
        break
    
    if vastus.replace(" ", "") == "".join(rida):
        print("Õige!")
        tase += 1
        time.sleep(1)
    else:
        print("Vale vastus, mäng läbi.")
        print("Õige rida oli:", " ".join(rida))
        print("Läbisid taseme:", tase)
        break
  