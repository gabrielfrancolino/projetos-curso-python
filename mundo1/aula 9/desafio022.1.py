# Correção do desafio 22: Crie um pograma que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiúsculas.
# O nome com todas as letras minúsculas.
# Quantas letras ao todo (sem considerar espaços).
# Quantas letras tem o primeiro nome.

nome = input("digite seu nome completo:").strip()
print("\n seu nome com todas as letras maiúsculas:\n{}".format(nome.upper()))
print("\n seu nome com todas as letras minúsculas:\n{}".format(nome.lower()))

n = nome.replace(" ","")
print("\n seu nome tem {} letras.".format(len(n)))

n1 = nome.replace(" ","<>")
nn = n1.find("<>")
print("\nseu primeiro nome tem {} letras.".format(nn))

#print("seu primeiro nome tem{} letras.".format(nome.find(" ")))

#separa = nome.split()
#print("seu primeiro nome tem {} letras.".format(len(separa[0])))