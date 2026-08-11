print("ola mundo")
livro = {
    "titulo":"dom casmurro",
    "autor":"machado de assis",
    "ano":1899,

}
print(livro["titulo"])
print(livro["ano"])

livro["ano"] = 1900
livro["editora"] = "garnier"

print(livro)


for chave, valor in livro.items():
    print(f"{chave}: {valor}")

if"ano"in livro:
   print("tem ano")

if "paginas" not in livro:
    print("nao tem paginas")

print("ola, mundo")

acervo = [
    {"titulo": "Dom Casmurro", "autor":  "Machado de Assis", "ano":1899},
    {"titulo": "vidas secas", "autor":  "Graciliano ramos", "ano" : 1938},
    {"titulo": "Grande Sertao", "autor": "Guimaraes Rosa", "ano" : 1956},
]

print("livros no acervo:", len(acervo))

for livro in acervo:
    print(f'{livro["titulo"]} ({livro["ano"]}) - {livro["autor"]}')

    procurado = input("Titulo: ")
    encontrado = None 

    for livro in acervo:
        if livro["titulo"] == procurado:
            encontrado = livro
            break 

    if encontrado:
        print(f'Autor: {encontrado["autor"]}') 
    else:
        print("Nao esta no acervo,")      

        acervo.apppend({"titulo": "Iracema", "autor": "jose de alencar"})

        for livro in acervo:
            print(livro["ano"])

        for livro in acervo:
            ano = livro.get("ano", "ano desconhecido")
            print(f'{livro["titulo"]}: {ano}')