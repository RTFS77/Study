# Conversão de tipos, coerção  
# type convertion, typecasting, coercion
# é o ato de converter um tipo em outro
# tipos imutáveis e primitivos: str, int, float, bool
# somar dois tipos usamos o sinal " + ". 
print(1 + 1) # -> " 2 "
# O python assume os nº inteiros e faz a soma, se for string ele não faz a soma e concatena os dois strings ->
print('a' + 'b') # -> " ab "
# existe funções para convertermos um tipo em outro tipo:
print('1', type('1')) # identifica o tipo -> " 1 <class 'str'> "
print(int('1'), type(int('1'))) # estamos a dizer que o nº é inteiro e o tipo também e ele identifica como um nº " int ".
print(int('1') + 1) # se identificarmos como sendo apenas nº int sem tipo ele identifica os tipos e faz a soma. -> " 2 "
print(float('1') + 1) # se identificarmos como float ele faz a mesma soma, mas adiciona uma casa décimal para se tornar em nº flutuante -> " 2.0 "
print(int('1'), type(int('1'))) # " 1 <class 'int'> "
print(type(float('1') + 1)) # apenas nos está a identificar o tipo que irá aparecer " <class 'float'> "
print(bool(' '))
print(str(11) + 'b') # estamos a identificar a string e a concatenar com a letra " b " e ele faz a soma.
#VARIÁVEIS
# Variáveis são usadas para salvar algo na memória do computador.
# PEP8: inicie variáveis com letras minúsculas, pode usar: números e underline " _ ".
# O sinal de = é o operador de atribuição. Ele é usado para atribuir um valor a um nome (variável).
# Uso: nome_variavel = expressão
#PEP8.org -> Ler o Guia de Estilos do Código de Python
nome_completo = 'Ruben Tiago Silva'
print(nome_completo) # ->  Ruben Tiago Silva
soma_dois_mais_dois = 2 + 2
print(soma_dois_mais_dois) # -> " 4 "
print(nome_completo, soma_dois_mais_dois)
#Variáveis são criadas para deixar o código mais legível e para não repetir coisas em lugares que os possamos repetir.
