# Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2 metros quadrados.

l = float(input('Digite a largura da sua parede em metros: '))
a = float(input('Digite a altura da sua parede em metros: '))
area = l * a
t = area / 2
print('\nPara pintar sua parede com {:.2f}m de largura e {:.2f}m de altura serão necessários {:.2f}L de tinta.\n'.format(l,a,t))
