def pyramid(n, lista=[]):
    if n == 0:
        return lista
    ones=[]
    for i in range(n):
        ones.append(1)
    lista = [ones] + lista
    return pyramid(n-1, lista)

print(pyramid(5))
