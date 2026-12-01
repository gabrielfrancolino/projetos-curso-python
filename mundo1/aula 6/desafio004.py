# Faça um programa que leia e mostre na tela seu tipo primitivo e todas as informa-
# ções possíveis sobre ele.

n = input("Digite algo: ")
print(n,"é numérico?")
print(n.isnumeric()) 

print(n,"é alfanumérico?")
print(n.isalnum()) 

print(n,"é um número decimal?")
print(n.isdecimal())

print(n,"está inteiramente em minúsculo?")
print(n.islower()) 

print(n,"está inteiramente em maiúsculo?")
print(n.isupper()) 

