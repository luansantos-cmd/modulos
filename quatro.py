def atividade4():   
    # variável global
    SISTEMA_ATIVO = True
    def validar_acesso(usuario, senha, prioridade=1):
        if SISTEMA_ATIVO and (usuario == "admin" or prioridade > 5):
            return True
        else:
            return False
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    prioridade = int(input("Prioridade (padrão = 1): ") or 1)

    acesso = validar_acesso(usuario, senha, prioridade)

    if acesso:
        print("Acesso concedido")
    else:
        print("Acesso negado")