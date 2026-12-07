'''
Questão 10 – Verificar anagramas

Crie sao_anagramas(a, b), verificando se duas strings têm as mesmas letras, com as mesmas
frequências, ignorando espaços e diferenças entre maiúsculas e minúsculas.
assert sao_anagramas('Roma', 'Amor') == True
assert sao_anagramas('casa', 'caso') == False
'''

def sao_anagramas(a, b):
    text_1 = a.lower().replace(" ", "")
    text_2 = b.lower().replace(' ', '')
    
    if len(text_1) != len(text_2):
        return False
    
    for letra in text_1:
        if text_1.count(letra) != text_2.count(letra):
            return False
    
    return True
# Testes 
assert sao_anagramas('Roma', 'Amor') == True
assert sao_anagramas('casa', 'caso') == False
assert sao_anagramas('Lucas', 'Sacul') == True
assert sao_anagramas('bola', 'loba') == True
assert sao_anagramas('casa', 'mansao') == False
print('Testes OK!!')
    