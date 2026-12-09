# Crie um programa que leia um número Real qualquer pelo teclado e mostre na tela a sua porção inteira. Ex: Digite um número: 6.127 O número 6.127 tem a parte inteira 6.

import math
n = float(input("\nDigite um número real: "))
print("\nO número {} formatado em inteiro é {}.\n".format(n,math.trunc(n)))
print("Esse mesmo número arredondado para cima é {} e para baixo é {}.\n".format(math.ceil(n),math.floor(n)))

