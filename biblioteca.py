acervo = []


def cadastrar(acervo):
    titulo = input("Digite o título: ")
    autor = input("Digite o autor: ")
    while True:
        try:
            ano = int(input("ano: "))
            break
        except ValueError:
            print("O ano precisa ser um numero. tente denovo.")

    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano
    }

    acervo.append(livro)

    print("Livro cadastrado.")


def consultar(acervo):
    titulo_procurado = input("Titulo: ")
    encontrado = False

    for livro in acervo:
        if livro["titulo"] == titulo_procurado:
            print(f'Autor: {livro["autor"]}')
            print(f'Ano: {livro.get("ano")}')
            encontrado = True
            break

    if encontrado == False:
        print("Nao esta no acervo.")


def listar(acervo):
    if len(acervo) == 0:
        print("Acervo vazio.")
    else:
        for livro in acervo:
            print(f'{livro["titulo"]} ({livro.get("ano")}) - {livro["autor"]}')

        print(f"Total: {len(acervo)} livros")


while True:
    print("\n===== BIBLIOTECA =====")
    print("1 - Cadastrar")
    print("2 - Consultar")
    print("3 - Listar")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    # Cadastrar
    if opcao == "1":
        cadastrar(acervo)

    # Consultar
    elif opcao == "2":
        consultar(acervo)

    # Listar
    elif opcao == "3":
        listar(acervo)

    # Sair
    elif opcao == "0":
        print("Programa encerrado.")
        break

    # Opção inválida
    else:
        print("Opcao invalida. Tente novamente.")


# 1. O que impede você de criar um livro sem ano?
# O programa pede o ano no cadastro e transforma o valor

#Parte 4 - Respostas da atividade

# 1) Nada. O dicionário aceita qualquer chave que você quiser colocar — ou não colocar. Se você tirar a linha do ano do código, o livro é cadastrado do mesmo jeito, só que sem essa informação.

# 2) O impedimento seria é pelo fato de que colocamos o ano em anos númerico, não por escrito como o exemplo citado na questão, portanto, nesse caso daria erro.

# 3) No cadastro (opção 1): adicionar input("Editora: ") e incluir a chave no dicionário.
# Na listagem (opção 3): incluir a editora na f-string de exibição.
#Na consulta (opção 2): incluir a editora na exibição do livro encontrado.