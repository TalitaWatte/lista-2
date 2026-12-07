#Caçador  de  Números  Primos:  
# Peça um número inteiro ao usuário. Use um laço for para testar por quantos números ele consegue ser dividido com resto zero (%).  
# Se  ele tiver exatamente 2 divisores (1 e ele mesmo), imprima "É um Número Primo!"

numero = int(input("Digite um número inteiro: "))
divisores = 0

for i in range(1, numero + 1):
    if numero % i == 0:
        divisores += 1

if divisores == 2:
    print("É um Número Primo!")
else:
    print("Não é um Número Primo!")