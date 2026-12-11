# Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último nome separadamente.
# EX: Ana Maria de Souza
# Primeiro: Ana
# Último: Souza

nome = input("\nDigite seu nome completo: ")
nome = nome.upper()
nome = nome.rstrip()
nome = nome.lstrip()
nome = nome.split()
nome = "_".join(nome)
print("Nome: ",nome,".")
a = nome.find("_")
b = nome.rfind("_") + 1
f = print(nome[:a])
l = print(nome[b:])
print("\nO primeiro nome é: {}. E o último é: {}.\n".format(nome[:a],nome[b:]))
