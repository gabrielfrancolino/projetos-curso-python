nome = input("Digite seu nome: ")
print('Prazer em te conhecer{:20}'.format(nome)) # Mostra o nome digitado com 20 espaços a direita
print('Prazer em te conhecer{:>20}'.format(nome)) # Mostra o nome digitado com 20 espaços a esquerda
print('Prazer em te conhecer{:^20}'.format(nome)) # Mostra o nome digitado com 20 espaços centralizados
print('Prazer em te conhecer{:=^20}'.format(nome)) # Mostra o nome digitado com 20 espaços centralizados e preenchidos com "="