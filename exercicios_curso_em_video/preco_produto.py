preco = float(input("Informe o preço do produto: "))

preco_a_vista = preco - (preco * 10/100)
preco_parcelado = preco + (preco * 8/100)

print(f"Preço do produto: R${preco:.2f}\nPreço à vista: R${preco_a_vista:.2f}\nPreço à prazo: R${preco_parcelado:.2f}")

