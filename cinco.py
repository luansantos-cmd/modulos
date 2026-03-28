def atividade5():   
    def resumo_vendas(lista_vendas):
        valor_total_geral = 0
        item_mais_caro = ""
        maior_valor = 0

        for venda in lista_vendas:
            valor_total_geral += venda["valor"] * venda["quantidade"]

            if venda["valor"] > maior_valor:
                maior_valor = venda["valor"]
                item_mais_caro = venda["item"]

        return (valor_total_geral, item_mais_caro)

    vendas = []

    print("Digite as vendas (digite 'fim' para encerrar)")

    while True:
        item = input("Item: ")
        if item.lower() == "fim":
            break

        valor = float(input("Valor unitário: "))
        quantidade = int(input("Quantidade: "))

        vendas.append({
            "item": item,
            "valor": valor,
            "quantidade": quantidade
        })

    resultado = resumo_vendas(vendas)
    print("\nResumo:")
    print("Valor total geral:", resultado[0])
    print("Item mais caro:", resultado[1])