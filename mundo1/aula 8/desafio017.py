# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa.

import math
co = float(input("\nDigite o comprimento do cateto oposto: "))
ca = float(input("\nDigite o comprimento do cateto adjacente: "))
print("\nO comprimento da hipotenusa é {:.2f}.\n".format(math.hypot(co,ca))) # A função hypot de math calcula a hipotenusa de um triângulo retângulo a partir do comprimento dos catetos oposto e adjacente.

### AGORA UTILIZANDO OUTRO MÉTODO, IMPORTANDO APENAS A FUNÇÃO hypot DE math: ##
from math import hypot
co1 = float(input('\nDigite o valor do cateto oposto: '))
ca1 = float(input('\nDigite o valor do cateto adjacente: '))
print('\nO valor da hipotenusa de um triângulo retângulo com co:{:.2f} e ca:{:.2f} é igual a {:.2f}.\n'.format(co1,ca1,hypot(co1,ca1)))