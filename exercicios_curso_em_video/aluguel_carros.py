distancia = float(input("Informe a quantidade de km perorrido com o carro: "))
dias = int(input("Informe a quantidade de dias que o carro foi alugado: "))

preco = (distancia * 0.15) + (dias * 60)

print(f"Você percorreu {distancia}km com um carro que foi alugado por {dias} dias")
print(f"O total a se pagar é de R${preco:.2f}")
