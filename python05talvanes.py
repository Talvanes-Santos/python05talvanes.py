

"""1 - Criar um código que faça uma calculadora que tenha as operações básicas(+,-,*,/).
O usuário deve informar a operação e os dois números para realizar o cálculo."""


def calculadora():
    print("Calculadora Básica")
    print("Operações: +, -, *, /")
    
    operacao = input("Digite a operação (+, -, *, /): ")
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    
    if operacao == '+':
        resultado = num1 + num2
        print(f"{num1} + {num2} = {resultado}")
    elif operacao == '-':
        resultado = num1 - num2
        print(f"{num1} - {num2} = {resultado}")
    elif operacao == '*':
        resultado = num1 * num2
        print(f"{num1} * {num2} = {resultado}")
    elif operacao == '/':
        if num2 != 0:
            resultado = num1 / num2
            print(f"{num1} / {num2} = {resultado}")
        else:
            print("Erro: Divisão por zero não é permitida.")
    else:
        print("Operação inválida.")

calculadora()

#----------------------------------- Fim do código ----------------------------------#

""""2 - Criar um código que registre as notas de alunos e calcular a média da turma."""

def calcular_media_turma():
    print("Cálculo da Média da Turma")
    num_alunos = int(input("Digite o número de alunos: "))
    
    notas = []
    for i in range(num_alunos):
        nota = float(input(f"Digite a nota do aluno {i + 1}: "))
        notas.append(nota)
    
    media = sum(notas) / num_alunos
    print(f"A média da turma é: {media:.2f}")
calcular_media_turma()
    

    #----------------------------------- Fim do código ----------------------------------#


"""3 - Criar um código que serve para verificar se uma senha digitada pelo usuário atende a critérios básicos de segurança."""

def verificar_senha():
    print("Verificação de Senha")
    senha = input("Digite a senha: ")
    
    tem_maiuscula = any(c.isupper() for c in senha)
    tem_minuscula = any(c.islower() for c in senha)
    tem_numero = any(c.isdigit() for c in senha)
    tem_caractere_especial = any(not c.isalnum() for c in senha)
    comprimento_valido = len(senha) >= 8
    
    if (tem_maiuscula and tem_minuscula and tem_numero and 
        tem_caractere_especial and comprimento_valido):
        print("Senha segura.")
    else:
        print("Senha insegura. A senha deve conter pelo menos 8 caracteres, incluindo letras maiúsculas, minúsculas, números e caracteres especiais.")
verificar_senha()

#----------------------------------- Fim do código ----------------------------------#

"""4 - Criar um código que serve para analisar números digitados pelo usuário, 
classificando-os como pares ou ímpares e contabilizando quantos de cada tipo foram inseridos."""

def analisar_numeros():
    print("Análise de Números Pares e Ímpares")
    numeros = input("Digite uma lista de números separados por espaço: ")
    lista_numeros = [int(num) for num in numeros.split()]
    
    pares = sum(1 for num in lista_numeros if num % 2 == 0)
    impares = sum(1 for num in lista_numeros if num % 2 != 0)
    
    print(f"Números pares: {pares}")
    print(f"Números ímpares: {impares}")
analisar_numeros()

#----------------------------------- Fim do código ----------------------------------#



