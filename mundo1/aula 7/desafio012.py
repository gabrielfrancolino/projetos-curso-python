# Faça um algorítmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.

p = float(input('Digite o valor do seu produto em reais: '))
d = p - (0.05 * p)
print('\nO novo valor do produto com desconto aplicado de 5% é de {:.2f}R$.\n'.format(d))
