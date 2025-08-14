
lista_notas = []
nome_aluno = '' #guadra o nome do aluno durante a operação
media = 0


#cadastrar os alunoos

def cadastro(): 
    global lista_notas, nome_aluno
    nome_aluno = input('Informe o nome do aluno: ') 
    for i in range (1, 6): #repetir o pedido de notas 
       nota = float(input('Informe a nota do aluno: ')) 
       lista_notas.append(nota)
    mensagem = 'Cadastro completo!'
    return mensagem
def calcular_media():  
  global media    
  media = sum(lista_notas) / len(lista_notas)  #sum - soma as listas & len -- quantidade de itens na lista 
  mensagem = f'Aluno: {nome_aluno}, sua media é de {media}'
  return mensagem 

def situacao(): 
    global media
    if media < 7:
        mensagem = f'REPROVADO. sua média é de {media}, infelizemente você está abaixo da média mínima (7.0)'
    elif media == 7:
       mensagem = f'APROVADO. sua média é de {media}, tá bem na média. Bom.'
    else:
       mensagem = f'APROVADO. Parabéns sua média foi de {media} !'
    return mensagem
def exibir_nota():
    maior = max(lista_notas)
    menor = min(lista_notas)
    mensagem = (f'A maior nota foi: {maior} e a  menor nota foi: {menor}')
    return mensagem
   
   