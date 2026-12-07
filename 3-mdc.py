"""
Questão 3 – Máximo divisor comum

Crie mdc(a, b), retornando o máximo divisor comum não negativo de dois inteiros. Para ambos
iguais a zero, lance Exception.
assert mdc(12, 18) == 6
assert mdc(-15, 25) == 5
"""

def mdc(a, b):
    if a == 0 and b == 0:
        return Exception
    
    a = abs(a)
    b = abs(b)
    
    while b != 0:
        resto = a % b
        a = b
        b = resto
        
    return a
# TESTES
assert mdc(12, 18) == 6
assert mdc(-15, 25) == 5
assert mdc(10, 5) == 5
assert mdc(0, 0) == Exception
assert mdc(8, 0) == 8
print('Teste OK!!!')