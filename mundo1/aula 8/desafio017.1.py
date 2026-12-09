# Correção do desafio 17: Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa.
'''
co = float(input("Digite o valor do cateto oposto:: "))
ca = float(input("Digite o valor do cateto adjacente: "))
h1 = (co**2) + (ca**2)
h = h1**0.5
print("O valor da hipotenusa é {:.2f}.".format(h))
'''
import math
co = float(input("Digite o valor do cateto oposto: "))
ca = float(input("Digite o valor do cateto adjacente: "))
h = math.hypot(co, ca)
print("O valor da hipotenusa é {:.2f}.".format(h))