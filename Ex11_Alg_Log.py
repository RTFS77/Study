#entradas
altura = float(input("Qual a sua altura? "))
sexo = input("Qual o seu sexo m/f? ")
#processamento
if sexo.lower() == "m" : #.lower serve para converter tudo o que for maiúsculo para minúsculo.
    peso_ideal = (72.7*altura) - 58
elif sexo.lower() == "f" : #.lower serve para converter tudo o que for maiúsculo para minúsculo.
    peso_ideal = (62.1*altura) - 44.7
else:
    peso_ideal = 0
    print("Sexo não reconhecido.")
#saída
print("O seu peso ideal é {0:.2f}".format(peso_ideal))