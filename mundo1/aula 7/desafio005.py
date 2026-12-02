# Faça um programa que leia um número inteiro e mostre o seu sucessor e seu antecessor.
n = int(input('\nDigite um número inteiro: '))
print('\nO número digitado foi {}, seu antecessor é {} e o seu sucessor é {}.\n{}'.format(n, n-1, n+1, '_' * 140)) # O ".format[...]'_' * 140" no final é para mostrar o caractere '_' 140 vezes na tela como forma organizacional.
