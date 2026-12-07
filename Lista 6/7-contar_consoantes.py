'''
Questão 7 – Contagem de consoantes

Crie contar_consoantes(texto), contando letras consonantais, sem diferenciar maiúsculas e
minúsculas; ignore números e símbolos.
assert contar_consoantes(Brasil) == 4
assert contar_consoantes(AEIOU) == 0
'''

def contar_consoantes(texto):
    if type(texto) != str:
        return Exception
    contador = 0
    vogais = 'aeiouáéíóúâêôãõ'
    
    for i in texto.lower():
        if i.isalpha() and i not in vogais:
            contador += 1
        
    return contador

# TESTES
assert contar_consoantes('Brasil') == 4
assert contar_consoantes('AEIOU') == 0
assert contar_consoantes('Mus39culo%$so') == 5
assert contar_consoantes(20) == Exception
assert contar_consoantes("13211sla") == 2
print('Testes OKK!')