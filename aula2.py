# Permite escrever um comentário
print("Comentario") # Na frente
# a linha anterior é só para escrever o "123"
print(123)
"""
Posso também usar o DocString 
para escrever o que quiser
ISTO NÃO É UM COMENTÁRIO
"""
print(456)
'''
também posso usar aspas simples para escrever notas ou explicar algo no código
ISTO NÃO É UM COMENTÁRIO
'''
print() #serve para fazer argumentos
print(12, 34) #posso fazer mais do que um argumento usando a " , " para adicionar mais.
print(12, 34) #se eu fizer CTRL+C na palavra print e depois CTRL+V na linha de baixo ele copia a linha inteira
print(13, 53, sep="JOAO") #posso usar um separador ( sep= ) para separar argumentos
print(13, 53, sep="-") #posso usar um separador ( sep= ) para separar argumentos
# \r\n -> CRLF
print(13, 53, sep="JOAO", end="\r\n") # o "end=" significa o final do print e uso o " \r\n " para fazer uma quebra de linha
print(13, 53, sep="JOAO", end="\n") # o "end=" significa o final do print e uso o " \r\n " para fazer uma quebra de linha
print(13, 53, sep="JOAO", end="##") # o "end=" significa o final do print e imprimo o " # " para finalizar.
#Print com letra maiúscula não existe. temos que respeitar a sintaxe e usar a letra minúscula.
"""
Python = Linguagem de programação
Tipo de tipagem = Dinâmica / Forte
str -> string -> texto
Strings são textos que estão dentro de Aspas
Podem ser Aspas Simples '' ou Aspas Duplas ""
"""
#Escape
print("Ruben \"Silva\"") #Posso usar a \" para colocar um texto dentro de aspas, para ser exibido dessa forma.
print('Ruben "Silva"') #Posso usar também aspas simples para exibir o texto e aspas duplas para destacar o que quiser no texto.
print('Explicito', 'é', 'melhor-que-implicito', sep='-')
""" O que significa tipagem dinâmica?
Que o tipo pode ser atribuído dinamicamento pelo Python"""
