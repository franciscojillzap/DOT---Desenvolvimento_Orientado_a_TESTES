"""
Questão 2 – Soma dos dígitos

Crie soma_digitos(numero), que some os algarismos de um inteiro, ignorando seu sinal.
assert soma_digitos(1234) == 10
assert soma_digitos(-507) == 12
"""

def soma_digitos(numero):
    if type(numero) != int:
        return Exception
    
    numero = str(numero).replace("-", "")
    soma = 0
    
    for i in str(numero):
        soma += int(i)
    return soma

#TESTEs
assert soma_digitos(1234) == 10
assert soma_digitos(-507) == 12
assert soma_digitos('slass') == Exception
assert soma_digitos(1.489) == Exception
assert soma_digitos(0) == 0
assert soma_digitos("") == Exception

print('Testes OK!!')