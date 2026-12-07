#Simulador  de  Juros  do  Cofrinho:  O  aluno  guardou  100  moedas  no  banco  mágico que  rende  10%  ao  mês.  
# Pergunte quantos meses ele vai deixar o dinheiro lá e use um for para calcular e mostrar o saldo atualizado mês a mês (juros compostos).


saldo = 100
meses = int(input("Digite o número de meses que deseja deixar o dinheiro no banco: "))
for mes in range(1, meses + 1):
    saldo *= 1.10  
    print(f"Mês {mes}: Saldo atualizado = {saldo} moedas")