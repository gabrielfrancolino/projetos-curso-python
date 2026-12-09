# Correção do desafio 18: Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.

import math
an = float(input("Digite o valor do ângulo em graus: "))
a = math.radians(an)
s = math.sin(a)
c = math.cos(a)
t = math.tan(a)
print("O seno do valor {:.2f} é {:.2f}, o cosseno {:.2f} e a tangente {:.2f}.".format(an,s,c,t))