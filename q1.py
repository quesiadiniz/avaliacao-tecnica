############### FUNC ################

def filtragem(lista):
    pares_10 = []

    if not lista:
        raise ValueError("Não há elemento na lista!")

    for i in range (len(lista)):
        if lista[i] > 10 and lista[i]%2 == 0:
            pares_10.append(lista[i])

    return pares_10

############ TEST ################

lista = [2, 3 ,4 ,5, 1]
print(filtragem(lista))
