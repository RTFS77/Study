a = 'A'
b = 'B'
c = 1.1
formato = ''

print(formato)  
# tudo em Python é 'objeto', tudo é tratado como método.
#
#
#input('Qual é o seu nome? ') #Quando colocamos input o sistema para nesta linha de código para interagirmos com ela
nome = input('Qual é o seu nome? ')
print(f'O seu nome é {nome=} ')

numero_1 = input('Digite um número: ')
numero_2 = input('Digite outro número: ')

int_numero_1 = int(numero_1)
int_numero_2 = int(numero_2)

print(f'A soma dos números é: {int_numero_1 + int_numero_2}')