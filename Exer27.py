#O  Elevador  Inteligente:  Um  prédio  tem  10  andares.  O  elevador  começa  no  andar  0. 
# Crie  um  menu  em  while  perguntando  para  qual  andar  o  usuário  quer  ir  (ou  -1  para sair). 
# Use um laço for interno para simular o elevador passando andar por andar (subindo ou descendo)até chegar no destino escolhido! 

andar_atual = 0
while True:
    destino = int(input("Digite o andar desejado (0 a 10) ou -1 para sair: "))
    if destino == -1:
        print("Saindo do elevador.")
        break
    elif 0 <= destino <= 10:
        if destino > andar_atual:
            for andar in range(andar_atual + 1, destino + 1):
                print(f"Subindo... Andar {andar}")
        elif destino < andar_atual:
            for andar in range(andar_atual - 1, destino - 1, -1):
                print(f"Descendo... Andar {andar}")
        else:
            print("Você já está nesse andar.")
        andar_atual = destino
    else:
        print("Andar inválido! Digite um número entre 0 e 10.")