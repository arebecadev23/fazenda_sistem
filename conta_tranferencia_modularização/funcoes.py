import random
saldo_corrente = 0
saldo_poupanca = 0

def conta_corrente(nome_titular): #chama o nome da pessoa que fez a conta
  numero_conta = random.randint(100,9999) # vai gerar um número aleatório
  mensagem = (f'{nome_titular}, fico feliz que tenha criado sua conta. Teu número de identificação é: > {numero_conta}')
  return mensagem #retorna a mensagem

  
def conta_poupanca(nome_titular): #chama o nome da pessoa que fez a conta
  numero_conta = random.randint(100,9999) # vai gerar um número aleatório
  mensagem = (f'{nome_titular}, fico feliz que tenha criado sua conta. Teu número de identificação é: > {numero_conta}')
  return mensagem #retorna a mensagem

def criar_conta(tipo_conta, nome_titular):
    if tipo_conta == 1:
        return conta_corrente(nome_titular) #durante a criação de conta, irá retornar aquilo que tem em conrta corrente
    elif tipo_conta == 2:
        return conta_poupanca(nome_titular) # retorna conta polpança
        
def sacar(conta_saque_escolha, valor_saque):
    global saldo_corrente, saldo_poupanca
    if conta_saque_escolha == 1:
        saldo_corrente -= valor_saque
        mensagem = (f"Saque realizado com sucesso, seu saldo é de: {saldo_corrente}")
        
        if saldo_corrente < 0:
            mensagem = ('Erro, saldo insuficiente! Deposite dinheiro')
            
    elif conta_saque_escolha == 2:
        saldo_poupanca -= valor_saque
        mensagem = (f"Saque realizado com sucesso, seu saldo é de: {saldo_poupanca}")


        if saldo_poupanca < 0:
            mensagem('Erro, saldo insuficiente. Deposite dinheiro.')
    return mensagem
def depositar(escolha_conta_deposito, valor_deposito):
    global saldo_corrente, saldo_poupanca

    if escolha_conta_deposito == 1:
        saldo_corrente += valor_deposito
        return f'Valor depositado com sucesso, sua conta agora possui o saldo de: R$ {saldo_corrente}'
        if valor_deposito < 0:
            print('Não é possível inserir valores negativos.')
    elif escolha_conta_deposito == 2:
        saldo_poupanca += valor_deposito
        return f'Valor depositado com sucesso, agora sua conta possui o saldo de: R$ {saldo_poupanca}'
    
        if valor_deposito < 0: 
            print('Não é possível inserir valores negativos.')
      
def transferencia():
    pass
def verifica_saldo(qual_conta):
    global saldo_corrente, saldo_poupanca
    if qual_conta == 1:
        mensagem = (f'o valor na sua conta é de: {saldo_corrente}')
    elif qual_conta == 2:
        mensagem = (f'o valor na sua conta é de: {saldo_poupanca}')
    return mensagem 
    