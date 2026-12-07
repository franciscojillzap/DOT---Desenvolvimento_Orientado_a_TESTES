"""
Questão 5 – Sequência de Fibonacci

Crie fibonacci(n), que retorne uma lista com os primeiros n termos da sequência iniciada por 0 e 1.
Para n negativo, lance Exception.
assert fibonacci(5) == [0, 1, 1, 2, 3]
assert fibonacci(0) == []
"""

def fibonacci(n):
    if type(n) != int:
        return Exception
    
    lista = [0, 1]
    
    if n == 0:
        return []
    
    for i in range(2, n):
        proximo = lista[i-1] + lista[i-2]
        lista.append(proximo)
    
    return lista

# TESTES
assert fibonacci(5) == [0, 1, 1, 2, 3]
assert fibonacci(2) == [0, 1]
assert fibonacci(0) == []
assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
assert fibonacci("sdf") == Exception
assert fibonacci(3.5) == Exception
print('Teste OK!!!')