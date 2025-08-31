# Tipos int e float
# int -> Número inteiro
# O tipo int repesenta qualquer número
# positivo ou negativo. int sem sinal é considerado positivo

print(11) # int
print(-11) # int

# float -> Número com ponto flutuante
# O tipo float representa qualquer número
# positivo ou negativo com ponto flutuante.
# float sem sinal é considerado positivo. 
print(1.1, 10.11)
print(0.0, -1.5)
# Se tem casa décimal é " float " se não tem é " int ".
#A função type mostra o tipo que o Python inferiu ao valor.
print(type('11')) #função type() identifica o tipo de texto, neste caso diz que é uma str pq está dentro de aspas. <class 'str'> 
print(type(11)) #neste caso diz que é um número int (inteiro) porque já foi exibido anteriormente como um numero inteiro. <class 'int'>  
print(type(1.1)) #diz que é um float pq temos um número com casa décimal. <class 'float'>
"""
Tipo de dado bool (boolean)
Ao questionar algo em um programa,
só existem duas respostas possíveis:
sim (True) ou não (False).
Existem vários operadores para "questionar".
Dentro eles o ==, que é um operador lógico que questiona se um valor é igul a outro
"""
print(10 == 10) #Estou a perguntar se 10 é igual 10 e ele responde " True " -> Verdadeiro
print(10 == 11) # 10 não é igual a 11 então temos a resposta " False " -> Falso
print(type(10 == 10)) # identifica o tipo usado anteriormente
print(type(10 == 11)) # Tipo de dado Boolean
# Qual o tipo de dado dos argumentos dentro da função print a seguir:
print(11, 1.1, True) # -> int. float, bool -> (Nº inteiro, Nº décimal, Tipo de Dado)
#Qual caractere é usado para separar as casas decimais em números de ponto flutuante? -> Ponto " . "
#O tipo de dado bool representa apenas dois valores na programação: Sim e Não (Verdadeiro e Falso).
#Expressões com dois sinais de igual (==), conferem se um valor é igual a outro valor e se eles são do mesmo tipo.

#O que o código abaixo retornaria?
print(10 == 10) # -> True
