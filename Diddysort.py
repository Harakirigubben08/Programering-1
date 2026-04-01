l1=[1,5,15,6,16,72,24,32,19,18,42,35,44,16]

def Diddysort(lista):
    lista = remove18(lista)
    lista = sort(lista)
    return lista

def remove18(lis):
    U18=[]
    for i in range(len(lis)):
        if lis[i]<18:
            U18.append(lis[i])   
    return U18

def issorted(lis):
    sorterad = True
    for i in range(len(lis)-1):
        if lis[i] > lis[i+1]:
            sorterad = False
    return sorterad

def sort (lis):
    while issorted(lis) == False:
        for i in range(len(lis)-1):
            if lis[i]> lis[i+1]:
                lis = swap(lis,i,i+1)

    return lis

def swap(Li,p1,p2):
    temp = Li[p1]
    Li[p1] = Li[p2]
    Li[p2] = temp
    return Li

print(l1)
l1=Diddysort(l1)
print(l1)