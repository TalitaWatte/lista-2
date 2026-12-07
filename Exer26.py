#A  Sequência  de  Fibonacci:  
# A famosa sequência matemática da natureza (0,  1,  1, 2,  3,  5,  8,  13...), 
# onde  o próximo número é sempre a soma dos dois anteriores.  
# Peça um número N e use um for para gerar os primeiros N termos dessa sequência. 

n = int(input("Digite um número N: "))

if n <= 0:
    print("Digite um número maior que zero.")
else:
    anterior = 0
    atual = 1
    ultimo = 0

    print(f"Os primeiros {n} números de Fibonacci são:")

    for i in range(n):
        print(f"{i + 1}º número: {anterior}")

        ultimo = anterior
        proximo = anterior + atual
        anterior = atual
        atual = proximo
