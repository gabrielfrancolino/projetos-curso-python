# Crie um pograma que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiúsculas.
# O nome com todas as letras minúsculas.
# Quantas letras ao todo (sem considerar espaços).
# Quantas letras tem o primeiro nome.

nome = input("\nDigite seu nome completo: ")
print("\nSeu nome com todas as letras maiúsculas fica assim:\n{}".format(nome.upper()))
print("\nSeu nome com todas as letras minúsculas fica assim:\n{}".format(nome.lower()))

comp = int(len(nome))
spaces = int(nome.count(" "))
c = comp - spaces
print("\nO seu nome tem {} letras (sem considerar espaços).".format(c))

s1 = nome.lstrip()
s = s1.find(" ")
print("\nSeu primeiro nome tem {} letras.".format(s))
