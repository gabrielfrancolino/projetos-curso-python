# Um professor quer sortear 4 alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome dos alunos e escrevendo o nome do escolhido.

import random
a = input("Digite o nome do primeiro aluno: ")
b = input("Agora do segundo: ")
c = input("Agora do terceiro: ")
d = input("Agora do último: ")
e = random.choice([a,b,c,d]) # random.choice aceita apenas um argumento, portanto se quiser utilizar com mais de um, coloque os componentes entre colchetes ou defina um nome para o conjunto que inclua todos os itens a serem escolhidos.
print("\nO aluno escolhido para apagar o quadro foi: {}!".format(e))
