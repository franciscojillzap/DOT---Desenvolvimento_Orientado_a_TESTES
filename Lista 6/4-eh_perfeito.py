"""
Questão 4 – Número perfeito

Crie eh_perfeito(n), que indique se um inteiro positivo é igual à soma de seus divisores positivos
próprios.
assert eh_perfeito(6) == True
assert eh_perfeito(10) == False
"""

def eh_perfeito(n):
    if type(n) != int:
        return Exception
    
    soma = 0
    for i in range(1, n):
        if n % i == 0:
            soma += i
    return soma == n

# TESTES
assert eh_perfeito(6) == True
assert eh_perfeito(10) == False
assert eh_perfeito(28) == True
assert eh_perfeito(12) == False
assert eh_perfeito(2) == False
assert eh_perfeito(12) == False
assert eh_perfeito("sla") == Exception
print('Teste OK!!')