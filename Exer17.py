#Validador  de  Nota  Escolar:  Peça  ao  professor  para  digitar  uma  nota  de  0  a  10. 
#Enquanto ele digitar um número inválido (menor que 0 ou maior que 10), o while deve prender o programa pedindo uma nota válida. 

nota = float(input("Digite uma nota de 0 a 10: "))
while nota < 0 or nota > 10:    
    print("Nota inválida! Digite uma nota entre 0 e 10.")
    nota = float(input("Digite uma nota de 0 a 10: "))
print(f"Nota válida! {nota}")
