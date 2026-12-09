import math
n = int(input('\nDigite um número: ')) # A variável 'n' receberá uma entrada do usuário formatada em número inteiro 'int'.
raiz = math.sqrt(n) # A variável raiz vai receber a função sqrt de math, operando a raiz quadrada da variável 'n'.
print('\nA raíz quadrada de {} é {}.'.format(n,raiz)) # Mostra na tela uma mensagem e as variáveis 'n' e 'raiz', onde n é o número digitado e raiz a raíz quadrada desse número.
print('\nA raíz quadrada de {} arredondada para baixo é {}.'.format(n,math.floor(raiz))) # Mostra na tela uma mensagem e as variáveis 'n' e a função 'floor' de math, operando o arredondamento para baixo da variável 'raiz'.
print('\nA raíz quadrada de {} arredondada para cima é {}.'.format(n,math.ceil(raiz))) # Mostra na tela uma mensagem e as variáveis 'n' e a função 'ceil' de math, operando o arredondamento para cima da variável 'raiz'.
print('\nA raíz quadrada de {} formatada em até 2 casas decimais é {:.2f}.'.format(n,raiz)) # Mostra na tela uma mensagem e as variáveis 'n' e 'raiz', onde n é o número digitado e raiz a raíz quadrada desse número, formatando a variável 'raiz' para mostrar apenas 2 casas decimais.

## AGORA UTILIZANDO OUTRO MÉTODO, IMPORTANDO APENAS A FUNÇÃO sqrt DE math: ##
# from math import sqrt
# n = int(input('\nDigite um número: '))
# raiz = sqrt(n)
# print('\nA raíz quadrada de {} é {:.2f}.'.format(n,raiz))
