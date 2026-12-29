estoque = [
    {"nome": "mouse", "preco": 50, "quantidade": 2},
    {"nome": "teclado", "preco": 120, "quantidade": 10},
    {"nome": "monitor", "preco": 900, "quantidade": 3},
    {"nome": "cabo", "preco": 20, "quantidade": 4},
    {"nome": "headset", "preco": 150, "quantidade": 8},
]
historico = [] # lista de do historico

def buscar_produto(estoque, nome): # função 
    for produto in estoque:
        if produto["nome"] == nome:
            return produto
    return None

def formatar_historico(historico):
    if not historico:
        return "Nenhuma pesquisa ainda."

    texto = "Histórico de pesquisas:"
    for numero, item in enumerate(historico, start=1):
        texto += f"\n{numero}. {item}"
    return texto

while True:
    print("\nProdutos cadastrados:")
    for produto in estoque:
        print(f"- {produto['nome']}")

    nome = input("Buscar produto ([H] histórico, [S] sair): ").strip().lower()

    if nome == "s":
        break

    if nome == "h":
        print(formatar_historico(historico))
        continue

    historico.append(nome)
    produto = buscar_produto(estoque, nome)

    if produto is None:
        print("Produto não existe no estoque.")
        continue

    while True:
        opcao = input("Ver [P] preço ou [Q] quantidade? ").strip().lower()

        if opcao == "p":
            print(f"Preço de {nome}: R$ {produto['preco']:.2f}")
        elif opcao == "q":
            print(f"Quantidade de {nome}: {produto['quantidade']}")
        else:
            print("Opção inválida.")

        acao = input("[C] continuar ou [V] voltar? ").strip().lower()

        while acao not in ("c", "v"):
            acao = input("Digite apenas C ou V: ").strip().lower()

        if acao == "v":
            break