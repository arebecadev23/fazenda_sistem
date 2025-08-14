from funcoes import *

while True:
    
    print('O que você quer fazer:\n 1- Criar conta \n 2 - Sacar \n 3- Depositar \n 4- Verificar saldo \n 5- Sair ')
    opcao = int(input('> '))
    match opcao:
        case 1:
            nome_titular = input('Informe o nome do titular da conta: ')
            tipo_conta = int(input('Qual conta você quer criar:\n [1] Conta corrente\n [2] Conta polpança\n >'))
            print(criar_conta(tipo_conta, nome_titular)) #chamo tudo que tem na criação de contas
        case 2:
            conta_saque_escolha = int(input('Em qual conta deseja realizar o saque?\n [1] Conta corrente \n [2] Conta polpança \n >')) #de onde o dinheiro sai
            valor_saque = float(input('Informe o valor de saque: ')) # quanto de dinheiro vai sair 
            print(sacar(conta_saque_escolha, valor_saque))
        case 3:
            escolha_conta_deposito = int(input('Em qual conta deseja realizar o deposito?\n [1] Conta corrente \n [2] Conta polpança \n >')) #onde entra o dinheiro
            valor_deposito = float(input('Informe o valor de deposito: ')) # quanto de dinheiro vai entar
            print(depositar(escolha_conta_deposito, valor_deposito))
        case 4:
            qual_conta = int(input('Qual conta você gostaria de verificar o saldo? \n [1] C. corrente \n [2] C. polpança'))
            print(verifica_saldo(qual_conta))
        case 5:
            print('Finalizado!')
            break
            
    