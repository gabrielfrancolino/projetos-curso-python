# Aqui é uma variação na qual utilizei os conhecimentos do exercício em questão para fazer códigos próprios
# esse projeto descobre o valor da hipotenusa com base nos valores dos catetos.

import math

c1 = float(input("Digite o valor do cateto 1 (em número inteiro ou real): "))
c2 = float(input('Digite o valor do outro cateto(também em número inteiro ou real): '))
h1 = ((c1 * c1) + (c2 * c2))
h =  math.sqrt(h1)
print('o valor da hipotnusa é igual a: {}'.format(h))