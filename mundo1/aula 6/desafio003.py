# Crie um programa que leia dois números e mostre a soma entre eles.
print('Esse é um programa que soma dois números.\n'
      'Vamos Lá!\n') # mensagem de boas vindas
n1 = float(input('Digite um valor: ')) # formata o input em número real "float"
n2 = float(input("Digite outro: ")) # input é número real
s = n1 + n2 # soma as variáveis
print(' a soma entre {} e {} é igual a {}.'.format(n1,n2,s)) # mostra o valor na tela
