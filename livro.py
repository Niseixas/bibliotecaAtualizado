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

