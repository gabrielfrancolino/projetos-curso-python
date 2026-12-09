# Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.

from math import radians, sin, cos, tan
an = float(input("\nDigite o valor do seu ângulo em graus: "))
a = radians(an)
print('\nO seno do ângulo digitado é {:.2f}, o cosseno {:.2f} e a tangente é {:.2f}.\n'.format(sin(a),cos(a),tan(a)))
