# Batalha  de  Turnos  (Herói  vs.  Goblin):  O  Herói  tem  100  de  vida  e  o  Goblin  tem  80. 
# Crie  um  loop  while  que  dure  enquanto  ambos  estiverem  vivos  (vida_heroi  >  0  and vida_goblin  >  0).  
# A  cada  turno,  peça  para  o  jogador  escolher:  1-Atacar  (tira  15  do Goblin)  ou  2-Curar  (recupera  10  do  Herói).  
# O  Goblin  sempre  contra-ataca  tirando  12 de vida. Mostre quem venceu no final! 

vida_heroi = 100
vida_goblin = 80
while vida_heroi > 0 and vida_goblin > 0:
    print(f"Vida do Herói: {vida_heroi}, Vida do Goblin: {vida_goblin}")
    acao = input("Escolha sua ação: 1-Atacar ou 2-Curar: ")
    
    if acao == "1":
        vida_goblin -= 15
        print("Você atacou o Goblin!")
    elif acao == "2":
        vida_heroi += 10
        print("Você se curou!")
    else:
        print("Ação inválida! Tente novamente.")
        continue
    
    vida_heroi -= 12
    print("O Goblin contra-atacou!")

if vida_heroi <= 0:
    print("O Goblin venceu!")
else:
    print("O Herói venceu!")