frase = 'Meu ápice é grande e poderoso' # a frase tem 29 palavras e recebe índices de 0 a 28. Índices são números atribuídos a cada letra da frase, começando do 0 até o último caractere. Por exemplo, a letra 'M' tem índice 0, a letra 'e' tem índice 1, e assim por diante.
print(frase[0]) # imprime a letra 'M'.
print(frase[0:4]) # imprime apenas "Meu " pois o índice 4 "á" não é incluído na fatia.
print(frase[0:5]) # imprime a palavra "Meu á", índice 0 até 4, mas exclui o índice 5.
print(frase[5:])# imprime "ápice é grande e poderoso" pois o índice 5 é o início da fatia e não há índice final especificado, então ele vai até o final da frase.
print(frase[:5]) # imprime a palavra "Meu á" pois o índice 5 é o final da fatia e não há índice inicial especificado, então ele começa do início da frase.
print(frase[::2]) # imprime a frase pulando de 2 em 2, ou seja, imprime apenas os caracteres nos índices pares.
print(frase[::-1]) # imprime a frase de trás para frente, ou seja, inverte a ordem dos caracteres.
print('video' in frase) # verifica se a palavra "video" está presente na frase, retornando True ou False.
print(frase.find('auge')) # encontra a posição da palavra "auge" na frase, retornando o índice ou -1 se não encontrar.
print(len(frase)) # retorna o tamanho da frase, ou seja, o número de caracteres que ela possui.
print(frase.count('a')) # conta quantas vezes a letra 'a' aparece na frase, retornando o número de ocorrências.