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

def somar (a,b):
    return a + b

def subtrair(a,b):
    return a-b

def multiplicar(a,b):
    return a*b

def dividir(a,b):
    return a/b


menu()

operacao = input('Insira a opção desejada?')
valor_1 = input('Insira o primeiro valor da operação')
valor_2 = input('Insira o segundo valor da operação')

if operacao == 1:
    somar(valor_1,valor_2)
elif operacao == 2:
    subtrair(valor_1,valor_2)
elif operacao == 3:
    multiplicar(valor_1,valor_2)
elif operacao == 4:
    dividir(valor_1,valor_2)

