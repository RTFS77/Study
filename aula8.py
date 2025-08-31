# if / elif      /else
# se / se não se / se não
entrada  = input('Você quer "entrar" ou "sair"? ')

if entrada == 'entrar' :
    print('Você entrou no sistema')
elif entrada == 'sair' :
    print('Você saiu do sistema')
else:
    print('Você não digitou nem entrar e nem sair')
# reproduz apenas os blocos verdadeiros, os restantes não serão reproduzidos. 

condicao = True
if condicao:
    print('Este é o código do if')
print('Fora do if')

condicao1 = False
condicao2 = False
condicao3 = True
condicao4 = False

if condicao1:
    print('Código para condição 1') #posso ter quantas linhas que quiser.
elif condicao2:
    pass # se não quiser escrever código posso usar o "pass" ou a elípse " ... " para escrever mais tarde.
elif condicao3:
    print('Código para condição 3')
elif condicao4:
    print('Código para condição 4')
else:
    print('Nenhuma condição foi satisfeita.')

    if 10 == 10:
        print('Outro if')
        