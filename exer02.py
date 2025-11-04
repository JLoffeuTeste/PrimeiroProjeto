# classificação de idade
idade = int(input("Digite sua idade: "))

if idade < 12:
    print(idade,"Criança")
elif idade <= 17:
    print(idade,"Adolescente")
elif idade <= 59:
    print(idade,"Adulto")
else:
    print(idade,"Idoso")