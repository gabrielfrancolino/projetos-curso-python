# O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

import random
al = ["Aline","Angélica","Gabriel","Jairo"]
a = random.sample(al, len(al)) # rando..sample() retorna uma lista com os elementos escolhidos de forma aleatória, sem repetições. O segundo argumento é o tamanho da lista que será retornada, no caso, o tamanho da lista original.
print("\nA ordem de apresentação ficou: {}\n".format(a))