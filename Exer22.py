#O  Limite  de  Tentativas  (Segurança  Bancária):  Melhore  o  exercício  do  Cofre  (nº  12). 
# Agora  o  usuário  tem  no  máximo  3  tentativas  para  acertar  a  senha.  
# Se  errar  as  3  vezes, o laço para e imprime "Cartão Bloqueado! Chamando os guardas!". 

senha = "dragao123"
tentativas = 0
while tentativas < 3:
    senha_digitada = input("Digite a senha: ")
    if senha_digitada == senha:
        print("Senha correta! Acesso concedido.")
        break
    else:
        tentativas += 1
        print(f"Senha incorreta! Tentativas restantes: {3 - tentativas}")
else:
    print("Cartão Bloqueado! Chamando os guardas!")