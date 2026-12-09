# Correção do desafio 20: O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

from random import shuffle
a1 = input("Digite o nome do primeiro aluno: ")
a2 = input("Digite o nome do segundo aluno: ")
a3 = input("Digite o nome do terceiro aluno: ")
a4 = input("Digite o nome do quarto aluno: ")
l = [a1, a2, a3, a4]
shuffle(l) # a função shuffle() embaralha a lista
print("A ordem de apresentação será: {}".format(l)) # a função shuffle() não retorna nada, apenas embaralha a lista, então não é necessário atribuir o resultado a uma variável.