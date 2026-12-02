n1 = int(input("Digite um valor: "))
n2 = int(input('Digite outro valor: '.format('')))
s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2
print('\nO resultado da soma é: {}\nDa multiplicação é: {}\nDa divisão é: {:.3f}\n'.format(s,m,d)) # Obsderve que a divisão foi formatada para mostrar apenas 3 casas decimais ":.3f".
print('A divisão inteira é: {}\nE a potência é: {}'.format(di,e), end=' ') # O "end=' '" serve para não quebrar a linha no final do print, ou seja, o próximo print vai continuar na mesma linha.