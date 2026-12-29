preco = float(input("Informe o preço original do produto: "))

desconto = preco * (5/100)
preco_final = preco - desconto

print(f"O preço do produto era R${preco:.2f}")
print(f"O desconto de 5% aplicado a esse preço foi: R${desconto:.2f}")
print(f"O preço final do produto é: R${preco_final:.2f}")