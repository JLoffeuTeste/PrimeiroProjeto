sal = float(input("Digite seu salário R$: ").replace(',','.'))
nome = input("Digite seu nome: ")

#Inss
if sal >= 2000:
    desconto = sal * 0.09
    percentual = 9
elif sal >= 3000:
    desconto = sal * 0.11
    percentual = 11
else:
    desconto = sal * 0.08
    percentual = 8

#Vale
if sal >= 2000:
    vale = sal * 0.06
else:
    vale = sal * 0.05

#Bonus
if sal >= 2000:
    bonus = sal + 1
else:
    bonus = sal + 200

#Cargo
if sal >= 2000:
    cargo = "Gerente"
elif sal >= 3000:
    cargo = "Alcionista"
else:
    cargo = "Vendedor"

salvale = sal - (vale + desconto)

print(f"nome: {nome} - {cargo}")
print(f"Desconto: R$ {desconto: .2f} {percentual}% aplicado".replace('.',','))
print(f"Salario liquido: R$ {salvale: .2f} Desconto vale transporte: {vale: .2f}".replace('.',','))
