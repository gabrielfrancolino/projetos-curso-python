# Correção do desafio 24: Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO".
"""
c  = input("\nDigite o nome da sua cidade: ").strip()
c = c.upper()
c1 = c[:5]
print("Sua cidade começa com a palavra SANTO?\nR= {}.".format("SANTO" in c1))
"""

c = input("Digite o nome da sua cidade: ").strip()
print("\nComeça com o nome SANTO?\n",c[:5].upper() == "SANTO")