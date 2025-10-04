'''
1.1 Adicione um arquivo chamado README.md à raiz de seu repositório. Nele, escreva o(s)
nome(s) completo(s) (sem abreviações) RA(s) do(s) integrante(s).

OBS: A extensão md vem de “markdown”. Se desejar conhecer mais, visite o LInk 1.1.1.

Link 1.1.1
https://about.gitlab.com/handbook/markdown-guide/
Faça um “commit” incluindo apenas o arquivo README.md

1.2 Crie um arquivo chamado menu.py.

1.3 Implemente uma função chamada menu que ofereça as seguintes opções ao usuário:
1. Somar
2. Subtrair
3. Multiplicar
4 . Dividir
0. Sair
A cada opção implementada, faça um novo commit.

1.4 Ao final, chame a função menu, faça um “commit” e marque-o como “importante”,
utilizando uma tag.

1.5 Faça “push” de todos os commits e da tag.
'''

def menu():
    print("""
    1. Somar
    2. Subtrair
    3. Multiplicar
    4 . Dividir
    0. Sair
    """)

menu()