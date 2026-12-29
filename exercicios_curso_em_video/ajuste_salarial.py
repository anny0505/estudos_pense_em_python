salario = float(input("Informe o salário de um funcionário: "))
salario_ajuste = salario + (salario * 15/100)

print(f"Salário original: R${salario:.2f}\nSalário com reajuste de 15%: R${salario_ajuste:.2f}")