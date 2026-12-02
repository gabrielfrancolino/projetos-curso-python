# Faça um programa que leia um número e mostre seu dobro, triplo e raiz quadrada.
n = int(input('\nDigite um número inteiro: '))
d = n * 2
t = n *3
r = n ** (1/2)
print('\nO número digitado foi {}, seu dobro é {}, seu triplo é {} e sua raíz quadrada é {:.3f}.\n'.format(n,d,t,r)) 