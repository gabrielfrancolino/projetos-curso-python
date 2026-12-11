# Correção do desafio 27: Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último nome separadamente.
# EX: Ana Maria de Souza
# Primeiro: Ana
# Último: Souza

n = str(input("\nDigite seu nome completo: ")).strip().upper()
n = n.split()
print("\nO primeiro nome é: {}. E o último é: {}.\n".format(n[0],n[len(n)-1]))
