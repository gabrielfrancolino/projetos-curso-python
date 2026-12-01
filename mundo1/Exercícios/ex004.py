# Faça um programa que leia um valor e mostre seus tipos primitivos na tela.

n = input('Digite algo: ')

print('O tipo primitivo desse valor é: ',type(n))
print('É um número? ',n.isnumeric())
print('Só tem espaços? ',n.isspace())
print('É alfabético?',n.isalpha())
print('É alfabumérico?',n.isalnum())
print('Está em maiúsculas?',n.isupper())
print('Está em minúsculas? ',n.islower())
print('Está capitalizada? ',n.istitle())