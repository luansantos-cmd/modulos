def atividade2():
    def classificar_dados(dado):
    if type(dado) == list:
        tipo_nome = "Lista"
        if len(dado) == 0:
            return f"{tipo_nome} vazia"
        return f"{tipo_nome}: primeiro = {dado[0]}, último = {dado[-1]}"

    elif type(dado) == set:
        tipo_nome = "Set"
        return f"{tipo_nome}: quantidade de elementos únicos = {len(dado)}"

    elif type(dado) == tuple:
        tipo_nome = "Tupla"
        soma = 0
        for num in dado:
            soma += num
        return f"{tipo_nome}: soma = {soma}"

    else:
        tipo_nome = "Desconhecido"
        return f"Tipo não suportado: {tipo_nome}"
    print("Digite um dado:")
    print("Exemplos: [1,2,3]  |  {1,2,3}  |  (1,2,3)")

    entrada = eval(input(">> "))

    resultado = classificar_dados(entrada)
    print(resultado)