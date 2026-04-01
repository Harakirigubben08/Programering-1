# ------- Funktioner -------
def addera(a, b):
    """
    Adderar talen a och b
    """
    return a+b

def subtrahera(a,b):
    """
    Subtraherar talet a med talet b
    """
    return a-b

def multiplicera(a,b):
    """
    Subtraherar talen a och b
    """
    return a*b

def dividera(a,b): 
    """
    Dividerar talet a med talet b
    """   
    return a/b

def nollställen(a,b,c):
    """
    Hittar nollstället på en andragradare
    """
    s = (-b)/2/a 
    u = s**2-(c/a)        
    svar = [s+(u**0.5), s-(u**0.5)]
    if u < 0:
        svar = ["inga reela tal","Tough luck buddy🐧🦧🙉 "]
    return svar

def derivera(x,n):
    """
    Hittar lutningen på en kurva
    """
    return svar 


# ------- Huvudprogram -------

val = ""
while val != "q":
    print(
            """
                    Välkommen till miniräknaren!
                1. Addera                   2. Subtrahera
                3. Multiplicera             4. Dividera
                5. Hitta nollställen        6. Derivera
                q. Avsluta
            """
        )
   
    val = input("Välj ett av alternativen -> ")

    if val == "1":
        tal1 = int(input("Välj det första talet att addera -> "))
        tal2 = int(input("Välj det andra talet att addera -> "))
        svar = addera(tal1, tal2)
        print(f"Summan är {svar}")
    elif val == "2":
        tal1 = int(input("Välj det första talet att subtrahera -> "))
        tal2 = int(input("Välj det andra talet att subtrahera -> "))
        svar = subtrahera(tal1, tal2)
        print(f"Differensen är {svar}")
    elif val == "3":
        tal1 = int(input("Välj det första talet att multiplicera -> "))
        tal2 = int(input("Välj det andra talet att multiplicera -> "))
        svar = multiplicera(tal1, tal2)
        print(f"Produkten är {svar}")
    elif val == "4":
        tal1 = int(input("Välj det första talet att dividera -> "))
        tal2 = int(input("Välj det andra talet att dividera -> "))
        svar = dividera(tal1, tal2)
        print(f"Kvoten är {round(svar,3)}")
    elif val == "5":
        a = int(input("Ge koefficienten framför x^2 -> "))
        b = int(input("Ge koefficienten framför x -> "))
        c = int(input("Ge konstanttermen -> "))
        svar = nollställen(a,b,c)
        if svar[0] == int:
            print(f"Nollställena är  {round(svar[0],)} och {round(svar[1],2)}")
        else:
            print ("Funktionen saknar nollställen, tough luck buddy🙉🙉🙉")
    elif val == 6:
        svar = derivera()


print("Programmet avslutas")