# nom = input("entrer votre nom : ")
# prenom =input("entrerv votre prenom")
# age = input("veuillez entrer votre age : ")
# print(f"Bonjour {nom} {prenom}, tu as {age} ans , bienvenu au campus nan : ")
# signes de deux nombres 
#####

# nbr = int(input("veuillez entrer le premier nombre :"))
# nbr1 = int(input("veuillez entrer le deuxieme nombre :"))
# if nbr*nbr1 >0 :
#     print("les  deux nombres ont le meme signe ")
# else:
#      print("les deux nombres sont de signe contraire ")
# programme qui affiche le contenu de deux nombres 


# nombre_photocopie = int(input("entrer le premier nombre svp :"))
# if nombre_photocopie <=10:
#     facture = nombre_photocopie*0.30
#     print(" vous etes facturer a ", facture ,"fcfa")
# elif nombre_photocopie <=30:
#     facture = (10*0.3)+(nombre_photocopie-10)*0.25
#     print(" vous etes facturer a", facture ,"fcfa")
# else:
#     facture = (10*0.3) +(20*0.25)+(nombre_photocopie -30)*0.20
#     print("vous etes facturer a ", facture ,"fcfa")
#    boucles tant_que
# i =0
# while i<5 :
#     i= i+1
#     print("hello world")
# else:
#     print("c'est la fin")



# projet de creation de calculatrice#

print("== projet de creation d'une calculatrice")
# saisir de deux nombres a l'utiisateur
nombre1= float(input("veuillez entrer un nombres : "))
nombre2 = float(input("veuillez entrer un  deuxieme nombres : "))
# choix des operations de l'utilisateur 
print("choisir une operation")
print("-, soustraction")
print("*, Multiplication")
print("/, Division")
print("+, somme")
operation =input("l'operation!")
if operation== "+":
    print("resultat = ",nombre1+nombre2)
elif operation=="-":
      print("resultat = ",nombre1-nombre2)
elif operation=="*":
      print("resultat = ",nombre1*nombre2)
elif operation=="/":
      if nombre2 !=0:
             print("resultat = ",nombre1/nombre2)
      else:
            print("division invalide ")
else:
      print("operateur invalide !")
            
                

    
    