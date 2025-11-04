#calculo desconto de renda
sal = float(input("Digite seu salário R$: "))

if sal >= 2000:
    desconto = sal * 0.09
    percentual = 9
    vale = desconto * 0.06
elif sal >= 3000:
    desconto = sal * 0.11
    percentual = 11
    desconto = * 0.05
elif sal < 2000:
    desconto = sal * 0.08
    percentual = 8
    vale = desconto * 0.05
else:
    desconto >= sal * 0.06
    percentual = 6

sal_liquido = sal - desconto

'''
" .2f " é usado para mostrar duas casas depois da virgula
ex: desconto = 675
     print(f"{desconto:.2f}")
    resultado: 675,00

''' 

print(f"Desconto: R$ {desconto: .2f} {percentual}% aplicado")
print(f"Salario liquido: R$ {sal_liquido: .2f}")

