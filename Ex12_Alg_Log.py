#entradas
p = float(input("Informe o peso dos peixes: "))
#processamento
if p > 50: #se o peso for maior do q 50kg
    m = (p - 50) * 4 #paga uma multa do peso - 50kg a multiplicar pelos 4€
    e = "excesso"
    print("Você deverá pagar € {0:.2f}".format(m))
else:
    m = 0
    e = 0
    print("Multas: {0}".format(m))
    print("Excesso: {0}".format(e))
#saída