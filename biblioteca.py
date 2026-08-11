
 

acervo = []

while True:
    print("\n===== BIBLIOTECA =====")
    print("1 - Cadastrar")
    print("2 - Consultar")
    print("3 - Listar")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    # Sair
    if opcao == "0":
        print("Programa encerrado.")
        break

    # Cadastrar
    if opcao == "1":
        titulo = input("Digite o título: ")
        autor = input("Digite o autor: ")
        ano = int(input("Digite o ano: "))

        livro = {
            "titulo": titulo,
            "autor": autor,
            "ano": ano
        }

        acervo.append(livro)

        print("Livro cadastrado.")

    # Consultar
    elif opcao == "2":
        titulo_procurado = input("Digite o título do livro: ")

        encontrado = False

        for livro in acervo:
            if livro["titulo"] == titulo_procurado:
                print(f'Autor: {livro["autor"]}')
                print(f'Ano: {livro.get("ano")}')
                encontrado = True
                break

        if encontrado == False:
            print("Nao esta no acervo.")

    # Listar
    elif opcao == "3":
        if len(acervo) == 0:
            print("Acervo vazio.")
        else:
            for livro in acervo:
                print(f'{livro["titulo"]} ({livro.get("ano")}) - {livro["autor"]}')

            print(f"Total: {len(acervo)} livros")

    # Opção inválida
    else:
        print("Opcao invalida. Tente novamente.")



     # 1. O que impede você de criar um livro sem ano?
# O programa pede o ano no cadastro e transforma o valor 

     # 2. O que impede alguém de escrever "ano": "mil oitocentos"?
# O uso de int() impede 

    # 3. Se amanhã todo livro precisar de editora, em quantos lugares do seu código você tem que mexer?
# Em um lugar: na criação do dicionário do cadastro.