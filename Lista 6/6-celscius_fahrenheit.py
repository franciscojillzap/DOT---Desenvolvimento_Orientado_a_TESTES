'''
Questão 6 – Conversão de temperatura

Crie celsius_para_fahrenheit(celsius), convertendo graus Celsius em Fahrenheit.
assert celsius_para_fahrenheit(0) == 32
assert celsius_para_fahrenheit(100) == 212
'''

def celsius_para_fahrenheit(celsius):
    if type(celsius) == str:
        return Exception
    
    f = (celsius * (9/5)) + 32
    return round(f, 1)

# TESTES]
assert celsius_para_fahrenheit(0) == 32
assert celsius_para_fahrenheit(100) == 212
assert celsius_para_fahrenheit(31) == 87.8
assert celsius_para_fahrenheit(2.5) == 36.5
assert celsius_para_fahrenheit('wwkk') == Exception
print('Testes OK!!!')