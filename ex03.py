num = float(input("Digite 1º numero: "))
num2 = float(input("Digite 2º numero: "))
op = input("Digite uma operação (subtração , divisão, multiplicação, adição): ").lower()

match op:
    case "divisão":
        print(f"Resultado: {num / num2} - operação escolhida: {op}")
    case "subtração":
        print(f"Resultado {num - num2} - operação escolhida: {op}")
    case "multiplicação":
        print(f"Resultado: {num * num2} - operação escolhida: {op}")
    case "adição":
        print(f"Resultado {num + num2} - operação escolhida: {op}")
    case _:
        print("não corresponde")