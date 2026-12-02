# Escreva um programa que converta uma temperatura digitando em graus Celsius e converta para graus Fahrenheit.

c = float(input('\nDigite a temperatura em Graus Celsius: '))
f = c * 1.8 + 32
print('\nA temperatura {:.2f}C convertida para Farenheit é de {:.2f}F.\n'.format(c,f))
