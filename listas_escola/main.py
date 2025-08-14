from escolinha_funcoes import *

while True: 
  menu = int(input('Ecolha uma das opções:\n [1] Cadastrar aluno\n [2] Exibir notas\n [3] Calcular média\n [4] Informar situação\n [5] Sair\n '))
  match menu: 
    case 1:
      print(cadastro())
    case 2:
      print(exibir_nota())
    case 3:
      print(calcular_media())
    case 4:
      print(situacao())
    case 5:
      lista_notas = 0
      nome_aluno = 0
      break
