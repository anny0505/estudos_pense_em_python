dinheiro = float(input("Quantos reais você tem na carteira? R$"))
dolar = dinheiro / 5.65
euro = dinheiro / 6.05

print(f"Com R${dinheiro:.2f} você consegue comprar US${dolar:.2f} ou €{euro:.2f}")

