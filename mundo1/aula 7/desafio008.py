# Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.

n = float(input(' Digite um valor em metros (m): '))
cm = n * 100
mm = cm * 10
print('\nO Valor em metros é: {:.2f}m, em cm: {:.2f}cm e em mm: {:.2f}mm.\n'.format(n,cm,mm))