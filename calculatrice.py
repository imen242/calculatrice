def calculatrice(num1,num2):
    operateur=input("enter operater(+,-,*,/) :   ")
    if operateur=="+":
        return num1+num2
    elif operateur=="-":
        return num1-num2
    elif operateur=="*":
        return num1*num2
    elif operateur=="/":
        if num2==0:
            return"error:division par zero impossible"
        return num1/num2
    else :
        return"error: operateur invalid"
while True:
    try:
        premiernombre=float(input("entrez le premier nombre:   "))
        deuxiemenombre=float(input("entrez le deuxieme nombre:  "))
        resultat= calculatrice(premiernombre,deuxiemenombre)
        print(f"le resultat est:  {resultat} \n " )
    except ValueError:
        print ("veuillez entrer des nombres valides.\n")
    quitter=input("un autre calcul??? (oui/non):    ").lower()
    if quitter!= 'oui':
        print("au revoir")
        break