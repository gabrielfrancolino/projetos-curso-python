# Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO".

c = input("\nDigite o nome da sua cidade: ")
c = c.upper()
c = c.lstrip()
c1 = c[:6]
print("Sua cidade começa com a palavra SANTO?\nR= {}.".format("SANTO" in c1))