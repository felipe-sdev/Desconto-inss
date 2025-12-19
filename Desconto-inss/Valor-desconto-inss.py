print("***BEM VINDO AO PROGRAMA DE CAUCULO DE VALORES DE DESCONTO NO INSS***")
remuneracao= float (input("POR FAVOR DIGITE O SEU SALARIO COM OS CENTAVOS"))
if remuneracao <= 1693.72:
    inss= float( remuneracao * 0.008)
elif remuneracao >= 1693.72 and remuneracao <= 2822.90:
    inss = remuneracao * 0.009
elif remuneracao >= 2822.91 and remuneracao <= 5645.40:
    inss = remuneracao * 0.11
else :
    inss = 621.04

print ("O valor do desconto do ins será de: \n","%.2f"% inss)
input("PRECIONE ENTER PARA SAIR ")
