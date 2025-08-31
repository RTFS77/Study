#Operações
adicao = 10 + 10
print('Adição', adicao)

subtracao = 10 - 5
print('Subtração', subtracao)

multiplicacao = 10 * 10
print('Multiplicação', multiplicacao)

divisao = 10 / 2 #float
print('Divisão', divisao)

divisao_inteira = 10 // 2
print('Divisão inteira', divisao_inteira)

exponenciacao = 2 ** 10
print('Exponenciação', exponenciacao)

modulo = 25 % 5 #resto da divisão
print('Módulo', modulo)
modulo = 55 % 2 #resto da divisão
print('Módulo', modulo)

print(10 % 8 == 0) # retorna a divisão de 10 por 8
print(16 % 8 == 0) #é par
print(10 % 2 == 0) 
print(15 % 2 == 0) #não é par

concatenacao = 'A' + 'B' + 'C'  
print(concatenacao)

concatenacao = 'Ruben' + 'Silva'
print(concatenacao)

a_dez_vezes = 'A' * 10
tres_vezes_Ruben = 3 * 'Ruben'
print(a_dez_vezes)
print(tres_vezes_Ruben)

# Precedência dos Operadores
#1. (n + n) -> primeiro o que está dentro dos parênteses
#2. **    -> depois a Exponenciação
#3. * / // %   -> divisão, multiplicação
#4. + -     -> Por último a soma e a subtração
conta_1 = 1 + 1 ** 5 + 5 # 7
# conta_1 = 1 + 1 + 5 = 7  -> primeiro vez-se a exponenciação e depois a soma.
print(conta_1)
#
conta_1 = 1 + int(0.5 + 0.5) ** 5 + 5 # 7
print(conta_1)
#
conta_1 = 1 + int(0.5 + 0.5) ** (5 + 5) # 2
print(conta_1)

# IMC = peso / (altura x altura)
nome = 'Ruben Silva'
altura = 1.72
peso = 70
imc = peso / altura ** 2
print(nome, 'tem', altura, 'de altura', )
print('pesa', peso, 'quilos e o seu IMC é', )
print(imc)
#Ruben Silva tem 1.72 de altura, 
#pesa 72 quilos e o seu IMC é
#23.661438615467823
#
imc = ... # a reticência (três pontos) na programação pode ser usado como placeholder, 
#quer dizer que se chama  elipses e não gera erros no código, ou seja,
#ainda vamos escrever o código naquele sítio e assim não dá erro.
nome = 'Ruben Silva'
altura = 1.72
peso = 70
imc = peso / altura ** 2
#
#Formatação de strings    -> f-strings
linha_1 = f'{nome} tem {altura:.1f} de altura' # o " .1f " diz quantas casas décimais queremos apresentar
linha_2 = f'pesa {peso} quilos e o seu IMC é' 
linha_3 = f'{imc:.2f}'
print(linha_1)
print(linha_2)
print(linha_3)
#
# print(nome, 'tem', altura, 'de altura', )
# print('pesa', peso, 'quilos e o seu IMC é', )
# print(imc)