#  Correção do desafio 25: Faça um programa que leia o nome de uma pessoa e diga se ela tem "SILVA" no nome.

nome = str(input("Digite seu nome completo: ").strip())
nome = nome.upper()
print("Seu nome tem SILVA?\nR= {}.".format("SILVA" in nome))