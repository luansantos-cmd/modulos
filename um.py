def atividade1():
    def super_calculadora(operacao, *args):
        if len(args) == 0:
            return "Erro: nenhum número foi fornecido"

        resultado = args[0]

        if operacao == "soma":
            for num in args[1:]:
                resultado += num

        elif operacao == "sub":
            for num in args[1:]:
                resultado -= num

        elif operacao == "mult":
            for num in args[1:]:
                resultado *= num

        elif operacao == "div":
            for num in args[1:]:
                if num == 0:
                    return "Erro: divisão por zero"
                resultado /= num

        else:
            return "Operação inválida"

        return resultado


    n1 = int(input("Número 1: "))
    n2 = int(input("Número 2: "))
    op = input("Operação (soma, sub, mult, div): ")

    resultado = super_calculadora(op, n1, n2)
    print("O resultado da operação é:", resultado)