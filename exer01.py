num = float(input("Digite um número: "))

if num > 0:
    print("O número é positivo")
elif num < 0:
    print("Onúmero é negativo")
else:
    print("O número é zero")

#verifica se é par ou impar

if num == int(num):
    if int(num) % 2 == 0:
        print("   e par")
    else:
        print("   e impar")
else:
    print("Esse número não é par e nem impar")