l1=[8,5,6,2,9,12,1,3]

def swap(Li,p1,p2):
    temp = Li[p1]
    Li[p1] = Li[p2]
    Li[p2] = temp
    return Li

def sort (lis):
    while issorted(lis) == False:
        for i in range(len(lis)-1):
            if lis[i]> lis[i+1]:
                lis = swap(lis,i,i+1)

    return lis

def issorted(lis):
    sorterad = True
    for i in range(len(lis)-1):
        if lis[i] > lis[i+1]:
            sorterad = False
    return sorterad

    

print (issorted(l1))
print(l1)
l1=sort(l1)
print(l1)
print(issorted(l1))
            
        