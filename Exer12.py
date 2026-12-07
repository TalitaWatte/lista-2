# O Cofre Persistente: Crie uma senha secreta (ex:  "dragao123"). 
# Use  um  laço  while que  peça  a  senha  ao  usuário  repetidamente.  
# Enquanto  ele  errar,  mostre  "Senha incorreta, tente novamente!". Quando acertar, encerre o loop e mostre "Cofre Aberto!". 

senha = "dragao123"
while True:
    tentativa = input("Digite a senha: ")
    if tentativa == senha:
        print("Cofre Aberto!")
        break
    else:
        print("Senha incorreta, tente novamente!")