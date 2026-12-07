#O  DESAFIO  DO  CHEFÃO  (O  Simulador  de  Fliperama): 
# Crie  um  sistema  completo de máquina de fliperama usando while True:. O jogador começa com 5 fichas. 
# A  cada  rodada,  o  menu  pergunta:  1  -  Jogar  Corrida  (custa  1  ficha),  2  -  Jogar Luta (custa 2 fichas), 3 - Comprar mais fichas, 4 - Sair. 
# O  sistema  deve  impedir  o  jogador  de  jogar  se  ele  não  tiver  fichas  suficientes para aquela máquina (if). 
# Quando  o  jogador  escolher  jogar,  rode  um  mini-loop  for  de  3  segundos ("Jogando...  Fase  1...  Fase  2...  Fase  3!")  antes  de  voltar  ao  menu  principal.  
# O programa  só  encerra  se  ele  escolher  4  ou  se  as  fichas  zerarem  e  ele  não quiser comprar mais! 


fichas = 5
while True:
    print(f"\nVocê tem {fichas} fichas.")
    print("Menu:")
    print("1 - Jogar Corrida (custa 1 ficha)")
    print("2 - Jogar Luta (custa 2 fichas)")
    print("3 - Comprar mais fichas")
    print("4 - Sair")
    
    escolha = input("Escolha uma opção: ")
    if escolha == "1":
        if fichas >= 1:
            fichas -= 1
            print("Jogando Corrida...")
            for fase in range(1, 4):
                print(f"Fase {fase}!")
        else:
            print("Você não tem fichas suficientes para jogar Corrida.")
    elif escolha == "2":
        if fichas >= 2:
            fichas -= 2
            print("Jogando Luta...")
            for fase in range(1, 4):
                print(f"Fase {fase}!")
        else:
            print("Você não tem fichas suficientes para jogar Luta.")
    elif escolha == "3":
        fichas += 5
        print("Você comprou mais 5 fichas!")
    elif escolha == "4":
        print("Saindo do fliperama. Até a próxima!")
        break
    else:
        print("Opção inválida! Tente novamente.")