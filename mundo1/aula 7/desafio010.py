# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
# Considere o valor do dólar = R$5,58

n = float(input('\nDigite quanto você tem em R$: '))
d = n / 5.58
print('\nCom seus R${:.2f} você pode comprar ${:.2f}.\n'.format(n,d)) 
