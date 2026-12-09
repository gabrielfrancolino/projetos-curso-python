## ANOTAÇÕES DA AULA 8: UTILIZANDO MÓDULOS

Assim como nosso corpo precisa de itens adicionais como comidas, bebidas e doces, para funcionar como deve, a mesma coisa é aplicável nos programas das mais diversas linguagens, que muitas vezes precisam de itens adicionais para fazer determinadas ações. Esses itens adicionais são as **bibliotecas**.

Para realizar a importação de bibliotecas usamos o comando **import** no python.
Ex: import bebida | import doce | Onde 'bebida' e 'doce' são bibliotecas, utilizando a analogia descrita.

Mas e se eu quiser somente importar um único item de uma biblioteca? Se eu só quiser, por exemplo, "beber" apenas vinho da biblioteca 'bebida' sem precisar necessariamente importar a biblioteca inteira, como faço para prosseguir?
Para importar apenas um item de uma bibliteca utilizamos o seguinte:
    from bebida import vinho # Adicionamos o comando 'from' para importar da biblioteca 'bebida' apenas o item 'vinho'. 
    
Agora temos como exemplo real do python 'math', uma biblioteca popular que contém várias funções e operadores:
    import math # Importa todos os operadores e funções dentro da biblioteca.
    from math import ceil # Importa apenas o operador 'ceil' da biblioteca 'math'.

Mas e se eu quiser importar mais de uma funcionalidade da biblioteca, como faço?
Para importar mais de uma funcionalidade utilizamos:
    from math import ceil,sqrt,[...] # Usamos apenas a vírgula para separar e importamos as funcionalidades que quisermos.

Alguns exemplos de operadores e funções do math e seus significados:
    ceil # Arredonda para mais.
    floor # Arredonda para menos.
    trunc # Remove números após a vírgula (se houver). Deixando apenas o número inteiro.
    pow # Eleva um número.
    sqrt # Tira a raíz quadrada de um número.
    factorial # Comando de fatorial. Ex: 3! = 3*2*1 = 6

Como posso ver quais bibliotecas eu consigo usar nos meus programas python?
1. Verificar versão do python no python console.
2. Acessar o site da Python Software Foundation.
3. Selecionar a versão do seu Python.
4. Procurar a seção "Library Reference" e clicar nela.
5. Agora só acessar a biblioteca que você deseja e saber mais sobre.

# Para ver quais bibliotecas disponíveis para importar, após digitar: import + space no código, aperte ctrl + space, assim mostrará todas elas.

# Para acessar mais bibliotecas (packages) que não vêm como padrão no python, dá para procurar na seção **PyPI** do site oficial do Python. Para adicionar no PyCharm a biblioteca emoji, por exemplo:
    import emoji # Retorna erro, mas ao clicar na palavra emoji, geralmente aparece uma lâmpadazinha, só clicar nela que já vai baixar o pacote no seu python.

# Para ver quais módulos estão disponíveis para instalação no seu PyCharm:
1. Na aba superior selecione "Preferences".
2. Na aba que abrir, vá no seu projeto e depois em "Project Interpreter".
3. Irá aparecer os módulos instalados listados, para adicionar e ver os módulos disponíveis, selecione o ícone "+" no canto inferior esquerdo da janela.