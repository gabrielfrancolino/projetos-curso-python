# Correção do desafio 16: Faça um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira. Ex: Digite um valor: 6.127. O valor digitado foi 6.127 e a sua porção inteira é 6.

import math
n = float(input('Digite um valor: '))
print('\nA porção inteira do número {} é {}.'.format(n,math.trunc(n)))