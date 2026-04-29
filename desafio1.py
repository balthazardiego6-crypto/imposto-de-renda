nome = str(input("Informe seu nome: "))
renda= float(input("Informe sua renda anual: "))
imposto = float (renda * 7.5 )
if (renda> 0):
    if (renda >0 and renda <= 31680):
        print("Nome: ", nome, "\n", "Com a renda de: ", renda ,"\n", "Você é isento de imposto de renda!")
    elif(renda >31681 and renda <= 50000):
        imposto = float ((renda * 7.5)/100 )
        print("\n","Nome: ",nome, "\n", "Com a renda de : ", renda, "\n","Você paga 7.5% de imposto",imposto)
    elif (renda >= 50001 and renda <= 80000):
        imposto = float ((renda * 15)/100 )
        print("Nome: ",nome,"\n", "Com a renda de: ", renda,"\n", "Você paga 15% de imposto", imposto)
    elif (renda >= 80000 and renda <= 120000):
        imposto = float ((renda * 22.5)/100)
        print("Nome: ", nome,"\n", "Coma  renda de: ",renda ,"\n"," Você paga 22.5% de imposto de renda!",imposto)
    
       
