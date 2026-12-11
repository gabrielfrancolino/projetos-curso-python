# Faça um programa que leia o nome de uma pessoa e diga se ela tem "SILVA" no nome.

nome = input("Digite seu nome completo: ")
nome = nome.upper()
n = "SILVA" in nome
print("\nSeu nome tem 'SILVA'?\nR= {}.".format(n))
