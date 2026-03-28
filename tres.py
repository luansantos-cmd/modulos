def atividade3():   
    def filtrar_estoque(limite, **kwargs):
        aprovados = {}

        for produto, preco in kwargs.items():
            if preco >= limite:
                aprovados[produto] = preco

        return aprovados


    limite = float(input("Digite o preço mínimo: "))

    print("Digite os produtos (nome e preço). Digite 'fim' para parar.")
    produtos = {}
    while True:
        nome = input("Nome do produto: ")
        if nome.lower() == "fim":
            break

        preco = float(input("Preço: "))
        produtos[nome] = preco
    resultado = filtrar_estoque(limite, **produtos)

    print("\nProdutos aprovados:")
    if len(resultado) == 0:
        print("Nenhum produto atende ao critério.")
    else:
        for nome, preco in resultado.items():
            print(f"{nome}: R$ {preco}")