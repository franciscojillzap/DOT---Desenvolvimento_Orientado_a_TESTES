'''
Questão 9 – Iniciais de um nome

Crie iniciais(nome), retornando as letras iniciais de cada palavra em maiúsculas, separadas por
pontos, ignorando espaços extras.

assert iniciais("Ana Maria Silva") == "A.M.S"
assert iniciais("joão pedro") == "J.P"
'''

def iniciais(nome):
    if type(nome) != str:
        return Exception
    
    letras = nome.split() #o split() separa o texto ex: bom, dia
    inicio = []

    for letra in letras:
        inicio.append(letra[0].upper())
        
    return ".".join(inicio)

# TEstes
assert iniciais("Ana Maria Silva") == "A.M.S"
assert iniciais("joão pedro") == "J.P"
assert iniciais("Lucas") == "L"
assert iniciais("Lucas      Ernandes") == "L.E"
assert iniciais(2) == Exception

print("Testes OK!!")
