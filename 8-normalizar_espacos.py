'''
Questão 8 – Substituição de espaços

Crie normalizar_espacos(texto), removendo espaços em branco das extremidades e reduzindo
sequências internas de espaços em branco a um único espaço.

assert normalizar_espacos(" bom dia ") == "bom dia";
assert normalizar_espacos("a\tb") == "a b"
'''

def normalizar_espaco(texto):
    
    texto = texto.strip()
    texto_2 = texto.split() #o split() separa o texto ex: bom, dia

    return " ".join(texto_2) #join vai juntar novamente as palavras mantendo 1 espaco " "

# TESTES

assert normalizar_espaco(" bom   dia ") == "bom dia"
assert normalizar_espaco("a\tb") == "a b"
assert normalizar_espaco("  ola    mundo  ") == "ola mundo"
assert normalizar_espaco("python") == "python"
assert normalizar_espaco("") == ""
print('TEste OK!!!')
