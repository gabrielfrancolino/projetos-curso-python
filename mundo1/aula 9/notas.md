## ANOTAÇÕES GERAIS SOBRE A AULA 9: MANIPULANDO TEXTO

No python todo texto é uma string (str) e sempre fica entre aspas simples '' ou duplas "".

Quando escrevemos a frase:
    frase = 'Orgulhe-se, você é forte!'
O python dá índices a cada letra da frase para guardar na memória, começando do zero e indo até o último número (nessa frase, do 0 ao 24):
    O r g u l h e - s e  ,    v  o  c  ê     é     f  o  r  t  e  !
    0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24

# Fatiamento
Consiste em fatiar as frases das mais diversas formas para os mais diversos fins através de códigos python. Exemplos:
    # Na frase citada anteriormente...

    print(frase[0]) # aqui, o comando mostrará na tela apenas o índice 0 "O".

    print(frase[0:9]) # aqui, o comando mostrará na tela do índice 0 ao 9 excluindo o 9 (isso é padrão na linguagem, sempre exclui o último índice citado, nesse caso o 9 "e"), ou seja: "Orgulhe-s".

    print(frase[0:10]) # aqui irá mostrar a primeira palavra por completo "Orgulhe-se", mostrando os índices de 0 à 10 com exceção do 10 ",".

    print(frase[0:10:2]) # aqui irá mostrar do índice 0 ao 10 com exceção ao 10 "pulando de 2 em 2" ':2', Ou seja, mostraria apenas: O g l e s

    print(frase[:10]) # quando omitimos de onde vai começar, ele começa sempre do zero por padrão, ou seja, mostrará na tela os índices de 0 a 10 com exceção ao 10: "Orgulhe-se"

    print(frase[12:]) # quando omitimos onde vai terminar, ele mostra do índice citado (12 nesse caso) até o fim da frase: "você é forte!"

    print(frase[12::10]) # aqui, omitimos onde iria terminar e depois adicionamos ":10", portanto, irá mostrar do índice 12 até o final "pulando" de dez em dez caracteres, nesse caso: "O" (índice 12) e "t" (índice 22). Como não tem mais caracteres na frase, ele mostra só até onde é possível.

# Análise
Consiste em analisar a composição das frases (string). Verificando sua composição e estrutura.
    # Ainda continuando com o mesmo exemplo de antes...

    len(frase) # "len" vem de "length" no inglês que significa "comprimento". Mostra qual o comprimento da frase.

    frase.count('o') # conta quantos "o" têm na frase, no caso da nossa: 2

    frase.count('o', 0, 13) # mostra quantos "o" têm entre 0 e 13 excetuando o 13. No nosso caso: 0

    frase.found('vo') # mostra onde começa na frase a str "vo". Saída: 12

    frase.find('bonito') # mostra onde começa na frase a str 'bonito'. Como não temos isso na nossa frase, a saída retorna -1, que significa que não foi encontrado.

    print('você' in frase) # mostra se na frase tem 'você', retornando True ou False.


# Transformação
Na transformção, podemos utilizar métodos para mudar certas coisas nos textos.
**Obs: No Python o computador consegue ler palavras de acordo com os espaços. Ou seja, na frase "Orgulhe-se, você é forte!" ele vai contar 4 palavras através disso, da identificação dos espaços.**

    # Seguindo a mesma frase...

    frase.replace('forte','fraco') # substitui na frase a palavra 'forte' por 'fraco'.

    frase.upper() # deixa tudo na frase em maiúsculo, o que já está se mantém.

    frase.lower() # deixa tudo na frase em minúsculo, o que já está se mantém.

    frase.capitalize() # deixa tudo na frase em minúsculo com exceção da primeira letra da frase qeu fica em maiúsculo.

    frase.tittle() # deixa todas as palavras da frase iniciando em maiúsculas e o restante (das letras das palavras) em minúsculas.

    frase.strip() # remove todos os espaços inúteis da string "frase", um exemplo seria se houvesse vários espaços num texto digitado, daí ele formata e remove os excedentes.

    frase.rstrip() # remove apenas espaços excedentes no final da frase.

    frase.lstrip() # remove apenas espaços excedentes iniciais da frase.


# Divisão
    # Ainda na frase em questão...
    frase.split() # quebra as palavras da frase e refaz elas com novos índices, ex: "Orgulhe-se," continua como está "você" recebe índices novos de 0 à 3 e assim se aplica nas outras palavras.


# Junção
    '-'.join(frase) # irá juntar as palavras que foram separadas com o caractere que você quiser, nesse caso foi usado o '-'.
