#entrada
valor_por_hora = float(input("Qual o valor que ganha por hora?")) #float é para apresentar números reais.
horas_trabalhadas = int(input("Quantas horas trabalhou neste mês?")) #int é para apresentar números reais.
#processamento
salario = horas_trabalhadas*valor_por_hora
#saída
print("Neste mês vai receber € {0:.2f}".format(salario)) # o :.2f quer dizer que vai apresentar o resultado com duas casas décimais à direita.