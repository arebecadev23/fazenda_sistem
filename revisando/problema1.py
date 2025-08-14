pedido = ''
quantidade = 0
conta = 0

def fazer_pedido():
    global conta, pedido, quantidade
    
    print('-- CARDÁPIO--\n [1] HAMBÚRGUER --- 10,00\n [2] BATATA FRITA --- 5,00\n [3] REFRIGERANTE --- 3,00')
    pedido = input('Informe uma opção: ')
    quantidade = int(input('Informe a quantidade: '))
    mensagem = (f'Pedido feito! ')
    return mensagem
   
def calcular_pedido(): #APENAS CALCULA O PEDIDO
    global conta, pedido, quantidade
    match pedido:
        case '1':
            item = 'Hambúrguer'
            valor_pedido = 10 * quantidade
            conta += valor_pedido  # fazer
            mensagem = (f'Teu {item} deu R$ {valor_pedido} ')
            return mensagem
        case '2':
            item = 'batata frita'
            valor_pedido = 5 * quantidade
            conta += valor_pedido
            mensagem = (f'Teu {item} deu R$ {valor_pedido} ')
            return mensagem

        case '3':
            item = 'Refrigerante'
            valor_pedido = 3 * quantidade
            conta += valor_pedido
            mensagem = (f'Teu {item} deu R$ {valor_pedido} ')
            return mensagem
        case _:
            mensagem = 'Opção indisponível!'
            return mensagem 
    return pedido, quantidade


def pagamento(dinheiro):
    global conta 

    validacao = validar_dinheiro(dinheiro)

    if validacao != 'Ok':
        return validacao # se o dinheiro não estiver ok, ela vai e usa a fnção de validar o dinheiro.

    elif dinheiro == conta:
        mensagem = f'Tua conta era de {conta}! Está certinho, Obrigada pela preferência. :)'
        conta = 0 #zerar a conta depois do pagamento
        return mensagem
    elif dinheiro > conta: #caso o dinheiro seja maior que a conta da pessoa 
        return calcular_troco(dinheiro)

   

def calcular_troco(dinheiro):
    global conta
    troco = dinheiro - conta
    mensagem = f'Sua conta foi de {conta}, seu troco é de R${troco}'
    conta = 0  # Zera a conta após o pagamento

    return mensagem

    

def validar_dinheiro(dinheiro):
    global conta
    if dinheiro < 0:
        mensagem = 'valores negativos não pagam!'
    elif dinheiro < conta:
        falta = conta - dinheiro
        mensagem = f'Valor não corresponde com seu pedido. Tua conta deu {conta}. Está faltando {falta}'
       
    else: 
        mensagem = 'Ok'
    return mensagem

def aplicar_desconto():
    global conta
    if conta >= 30:
        desconto = 10
        conta -= desconto
        mensagem = f'teu desconto vai ser de R$ {desconto}, teu pedido fica com valor de {conta}'
     
    elif conta >= 20:
        desconto = 5
        conta -= desconto
        mensagem = f'teu desconto vai ser de R$ {desconto}, teu pedido fica com valor de {conta}'
    
    elif conta >= 15:
        desconto = 3
        conta -= desconto
        mensagem = f'teu desconto vai ser de R$ {desconto}, teu pedido fica com valor de {conta}'
        
    else: 
        mensagem = 'Infelizmente sua compra não tem direito ao desconto, temos descontos a partir de R$ 15,00'
        
    return mensagem
    
def mostrar_conta():
    global conta
    return f"Sua conta é de R$ {conta}"
