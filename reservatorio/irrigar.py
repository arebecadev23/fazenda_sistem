def irrigar_plantacao(qtd_agua, qtd_irrigacao):
    ## apenas pega quanto tem de agua no reservatoria e subtrai da irrigação a ser feita.
    ##obs: colocar algo pra ficar bonitinho
    verifica_nivel(qtd_agua, qtd_irrigacao)
    mensagem = 'Irrigando... \n Irrigado com sucesso'
    return mensagem
    
def verifica_nivel(qtd_agua, qtd_irrigacao):
    valor_final = qtd_agua - qtd_irrigacao
    if valor_final < (20/100 * qtd_agua):
        mensagem = 'O seu nível de água está abaixo de 20% do total. Lembre-se de enche-lo novamente!'
    else:
        mensagem = f'O nível de água no seu reservatório é de {valor_final}'
    return mensagem 



    #retornar mesagem de alerta
    
def agua_suficiente(qtd_agua, qtd_irrigacao):
    if qtd_agua < qtd_irrigacao:
        mensagem = 'Não tem água suficiente para irrigar. Tenta mais tarde :)'
    elif qtd_agua == qtd_irrigacao:
        mensagem = 'Quantidade de água no limite, lembre-se de reabastecer.'
    else: 
        mensagem = 'Liberado para irrigação!'
    return mensagem 

    pass
def reabastecer(qtd_reabastecer, nivel_atual):
    qtd_reabastecer += nivel_atual
    mensagem = f'Seu nivel deposi do reabastecimento foi de: {nivel_atual}'
    return mensagem 
    #retornar o valor reabastecido
    pass


