idade = float(input("Digite sua idade: "))

match idade:
    case _ if idade < 12:
        print("criança")
    case _ if idade < 18:
        print("adolescente")
    case _ if idade < 60:
        print("adulto")
    case _ if idade >= 60:
        print("melhor idade")
    case _:
    print("Idade invalida")