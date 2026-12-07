"""
Questão 1 – Potenciação

Crie potencia(base, expoente), para expoentes inteiros positivos, negativos e zero. Para base zero e
expoente negativo, lance Exception.
assert potencia(2, 3) == 8
assert potencia(2, -2) == 0.25
"""

def potencia(base, expoente):
    
    if base == 0 and expoente <0:
        return Exception
    
    if type(base) != int or type(expoente) != int:
        return Exception
    
    return base ** expoente

#TESTES
assert potencia(2, 3) == 8
assert potencia(2, -2) == 0.25
assert potencia(0, -4) == Exception
assert potencia('wks', 'saks') == Exception
assert potencia('kkk', '') == Exception

print('Teste OK!!')
