# Correção do desafio 026: Faça um programa que leia uma frase pelo teclado e mostre:
# Quantas vezes aparece a letra "A"
# Em que posição ela aparece a primeira vez
# Em que posição ela aparece a última vez

frase = str(input("\nDigite uma frase: ")).strip().upper()
print("""\nA letra A aparece {} vezes na frase digitada.\n
A letra A aparece primeiro na posição {}.\n
A letra A aparece por último na posição {}.\n""".format(frase.count("A"),frase.find("A")+1,frase.rfind("A")+1))
