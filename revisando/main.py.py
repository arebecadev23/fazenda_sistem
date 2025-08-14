from problema1 import *
print('Restaurante Fominha')

while True:
    escolha = int(input(' 1 - Fazer Pedido \n 2 - Pagar Pedido \n 3 - Aplicar Desconto \n 4- Consultar conta \n 5 - Sair\n > '))
    match escolha: 
        case 1:
            print(fazer_pedido())
            print(calcular_pedido())
        case 2: 
            dinheiro = float(input('Informe a quantia em dinheiro: '))
            print(pagamento(dinheiro))
        

        case 3:
            print(aplicar_desconto())
        case 4:
            print(calcular_pedido())
            print(mostrar_conta())
            
        case 5:
            print('Volte sempre, aqui no fominha matamos a SUA fominha :) ')
            break

