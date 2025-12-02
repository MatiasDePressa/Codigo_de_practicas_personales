#Codigo Sin terminar
def pyramid(n):
    lista=[]
    s= ""

    for i in range(1,n+1):
        for j in range(1,n+1):
            if j == i:
                s += "*"
            #elif j < i:
                #s += f"{j}"
            else:
                s += f"{j}"
        lista.append(s)

    return lista

print(pyramid(5))