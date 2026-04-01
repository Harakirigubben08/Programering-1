import random as rand

print("Vad vill du göra?")
print("1.  Titta på hela listan            2.  Titta på en specifik list position \n3.  Lägg till ett värde i listan    4.  Ta bort ett värde ur listan \n5.  Sortera lista                   6.  Beräkna listans medelvärde \n7.  avsluta")

listornaslistigalista = [4,5,6,7,9,2]

vad = int(input("Vad vill du göra? --> "))

if vad == 1:
    print(f"{listornaslistigalista}")

elif vad == 2:
    pos = int(input("vilken position? --> "))
    hej = listornaslistigalista.pop(pos)
    print(f"{hej}") 

elif vad == 3:
    num = int(input("Vilket nummer vill du lägga till? --> "))
    listornaslistigalista.append(num)

elif vad == 4: 
    