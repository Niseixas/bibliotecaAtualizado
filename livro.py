print("Hello, word!")

def media(notas) :
    return sum(notas) / len(notas)      #return entrega o resultado


def situacao(nota, corte=7.0):
    if nota >= corte:
        return"aprovado"
    return "recuperacao"


def min_max(notas):
    return min(notas), max(notas)

notas = [7,9, 5]
print(media(notas))
print(situacao(8))
print(situacao(8,8.5))
menor, maior = min_max(notas)
print(menor, maior)