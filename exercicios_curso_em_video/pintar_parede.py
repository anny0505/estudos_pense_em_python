largura = float(input("Informe a largura da parede a ser pintada: "))
altura = float(input("Informe a altura da parede a ser pintada: "))

area = largura * altura
tinta = area/2

print(f"A parede possui dimensão de {largura}x{altura} e sua área é de {area:.2f}m²")
print(f"Você vai precisar de {tinta:.2f}l de tinta para pintar essa parede")