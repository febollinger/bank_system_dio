from datetime import datetime, timedelta

menu = '''
1 - Depósito
2 - Saque
3 - Extrato
4 - Sair
'''

saldo = 0
extrato = ""
deposito = 0
QUANTIDADE_SAQUE = 3
numero_saque = 1
valor_limite_saque = 500
data_salva = datetime.now().date()
verificacao_data = datetime.now().date()


while True:
    print(menu)
    opcao_escolhida = input("Escolha uma opção: ")

    if opcao_escolhida == "1":
        valor_depositado = float(input("Digite o valor do depósito:"))

        if valor_depositado > 0:
            saldo += valor_depositado
            extrato += f"Depósito: R$ {valor_depositado:.2f} \n"
            print(f"R$ {valor_depositado:.2f} depositado. ")
        else:
            print("Operação falhou, tente novamente mais tarde.")

    elif opcao_escolhida == "2":
        valor_do_saque = float(input("Informe o valor do saque: R$ "))

        if verificacao_data - data_salva >= timedelta(days=1):
            numero_saque = 1
            #Atualização da data
            data_salva = verificacao_data
            

        if numero_saque > QUANTIDADE_SAQUE:
            print("Limite de saque atingido. Tente novamente amanhã !")
        elif valor_do_saque > valor_limite_saque:
            print("Operação inválida. Limite para saque de R$ 500.00")
        elif valor_do_saque <= saldo:
            numero_saque += 1
            saldo -= valor_do_saque
            extrato += f"Saque: R$ {valor_do_saque:.2f} \n"
            print(f"Valor sacado: R$ {valor_do_saque:.2f} \n")
        else:
            print("Saldo insuficiente \n")

    elif opcao_escolhida == "3":
        print("\n ==================== EXTRATO =====================")
        print(f"{extrato} \n")
        print(f"Saldo: R$ {saldo:.2f} \n")
        print("\n ==================================================")

    elif opcao_escolhida == "4":
        break
    else:
        print("Operação inválida, por favor selecione a opção desejada.")
