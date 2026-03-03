############### FUNC ################

def inversao_frase(string):

    inversao = []
    palavras = string.split()
    qntdd_palavras = len(palavras)

    while (qntdd_palavras != 0):
        inversao.append(palavras[qntdd_palavras-1])
        qntdd_palavras-=1

    return inversao


################ TEST #################

frase = 'Meu nome é Quesia !'
print(*inversao_frase(frase))