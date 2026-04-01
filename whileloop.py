import random as rand

i = rand.randint (1,10)

läggav = 0

while läggav == 0:
    gissning = int(input("Vilket tal tänker jag på mellan 0 och nix?"))

    if gissning == i:
        print ("Ratt!!!!")
        break
    elif gissning < i:
        print ("talet är större")
    elif gissning > i:
        print ("talet är mindre")