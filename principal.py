from acervo import cadastrar, buscar

livros = []

titulo = input("Titulo: ")
autor = input("Autor: ")
ano = (input("Ano: "))
cadastrar(livros, titulo, ano) 
achado = buscar(livros, input("buscar: "))
if achado:
    print(achado["autor"])
else:
    print("nao esta no acervo.")