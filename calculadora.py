x = 0
y = 0
while True:
    print("Calculadora")
    print("digite o primeiro número")
    print("digite o segundo número")
    while True:
        try:
            x = float(input())
            y = float(input())
            break
        except ValueError:
            print("Digite um número válido")
            # Aqui é a parte onde o usuario coloca o numero de entrada, se ele colocar um valor que não seja um número, o programa irá mostrar a mensagem "Digite um número válido" e continuará pedindo para o usuário digitar um número válido.
    print("Escolha a operação")
    print("s - Soma")
    print("m - Multiplicação")
    print("d - Divisão")
    op = input()
    if op == "s":
        print("Resultado: " + str(x + y))
    elif op == "m":
        print("Resultado: " + str(x * y))
    elif op == "d":
        print("Resultado: " + str(x / y))
    else:        print("Operação inválida")
    print("Deseja continuar? (s/n)")
    cont = input()
    if cont != "s":
        break