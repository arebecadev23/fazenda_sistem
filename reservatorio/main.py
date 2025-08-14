from irrigar import irrigar_plantacao, verifica_nivel, agua_suficiente, reabastecer
print('Reservatório de agua')


qtd_agua = float(input('Informe a quantidade água presente no seu reservatório: '))
nivel_atual = qtd_agua # assim, sempre que colocar mais agua, vai direto pro nivel atual.
qtd_irrigacao = float(input('Informe quanto será usado na irrigação: '))
while True:
    print(' 1 - Irrigar\n 2 - Nível do Reservatório\n 3 - Reabastecer Reservatório\n 4 - Sair ')
    op = int(input("Escolha uma das opções:\n> "))
    match op:
        case 1:
            print(irrigar_plantacao(qtd_agua,qtd_irrigacao))
            
        case 2:
            
            print(verifica_nivel(qtd_agua, qtd_irrigacao))
        case 3:
            qtd_reabastecer = int(input('Informe a quantidade para reabastecimento: '))
            print(reabastecer(qtd_reabastecer, nivel_atual))
        case 4:
            print('Finalizamos por aqui. :)')
            break