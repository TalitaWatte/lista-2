#O  Caixa  de  Supermercado:  Crie  um  programa  que  pede  o  preço  de  vários produtos  usando  while. 
# O  caixa  continua  somando  os  preços  até  que  o  operador  digite 0 (zero). 
# Quando digitar 0, o loop para e mostra o valor total da compra. 

total = 0.0
while True: 
    preco = float(input("Digite o preço do produto (ou 0 para finalizar): "))
    if preco == 0:
        break
    total += preco
print(f"Valor total da compra: R$ {total}")