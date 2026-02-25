num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("\n-------------------------------")
print("Escolha a operação:")
print("1 - Adição (+)")
print("2 - Subtração (-)")
print("3 - Multiplicação (×)")
print("4 - Divisão (÷)")
print("-------------------------------")

operacao = input("Digite o número da operação desejada: ")

if operacao == "1":
    resultado = num1 + num2
    simbolo = "+"
elif operacao == "2":
    resultado = num1 - num2
    simbolo = "-"
elif operacao == "3":
    resultado = num1 * num2
    simbolo = "×"
elif operacao == "4":
    if num2 != 0:
        resultado = num1 / num2
        simbolo = "÷"
    else:
        print("Erro: Divisão por zero não é permitida.")
        resultado = None
else:
    print("Operação inválida!")
    resultado = None


if resultado is not None:
    print(f"{num1} {simbolo} {num2} = {resultado}")
