# Faça um algorítmo que leia um salário de um funcionário e mostre seu novo salário, com 15% de aumento.

s = float(input('\nDigite seu salário em R$: '))
ns = s + (s * 0.15)
print('\nSeu novo salário agora com o aumento de 15% é de {:.2f}R$.\n'.format(ns))
