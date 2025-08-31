#entrada
quantidade_minima = int(input("Informe a quantidade mínima: "))
quantidade_maxima = int(input("Informe a quantidade máxima: "))
#processamento
stock_medio = (quantidade_minima + quantidade_maxima) / 2
#saída
print("O stock médio é {0}".format(stock_medio))
