#VARIÁVEIS
# Variáveis são usadas para salvar algo na memória do computador.
# PEP8: inicie variáveis com letras minúsculas, pode usar: números e underline " _ ".
# O sinal de = é o operador de atribuição. Ele é usado para atribuir um valor a um nome (variável).
# Uso: nome_variavel = expressão
#int_um = bool('1')
#print(int_um, type(int_um))
nome = 'Ruben'
idade = 30
maior_de_idade = idade >= 18
print('Nome: ', nome, 'Idade: ', idade)
print('É maior?', maior_de_idade)
#
nome = 'Ruben'
sobrenome = 'Silva'
idade = 28
ano_nascimento = 2023 - idade # poderia utilizar diretamente o ano de " 1995 "
maior_de_idade = idade >= 18 #maior ou igual  18 anos. Se sim aparece ' True '
altura_metros = 1.72
print('Nome:', nome)
print('Sobrenome: ', sobrenome)
print('Idade: ', idade)
print('Ano de nascimento: ', ano_nascimento)
print('É maior de idade?', maior_de_idade)
print('Altura em metros: ', altura_metros)