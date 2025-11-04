fruta = input("Digite uma futra: ").lower()
match fruta:
    case "maçã":
        print("é uma maçã")
    case "banana":
        print("é uma banana")
    case _:
        print("escolha errada")