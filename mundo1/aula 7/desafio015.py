# Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.

k = int(input('\nDigite quantos km foram percorridos com o carro alugado: '))
d = int(input('Agora digite quantos dias ele ficou com você: '))
v = (d * 60) + (k * 0.15)
print('\nO valor total a ser pago será de {:.2f}R$.\n'.format(v))
