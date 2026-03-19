# nom = input("entrer votre nom : ")
# prenom =input("entrerv votre prenom")
# age = input("veuillez entrer votre age : ")
# print(f"Bonjour {nom} {prenom}, tu as {age} ans , bienvenu au campus nan : ")
 
# ####

# nbr = int(input("veuillez entrer le premier nombre :"))
# nbr1 = int(input("veuillez entrer le deuxieme nombre :"))
# if nbr*nbr1 >0 :
#     print("les  deux nombres ont le meme signe ")
# else:
#      print("les deux nombres sont de signe contraire ")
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
# i =0
# while i<5 :
#     i= i+1
#     print("hello world")
# else:
#     print("c'est la fin")

# print("== projet de creation d'une calculatrice")
# # saisir de deux nombres a l'utiisateur
# nombre1= float(input("veuillez entrer un nombres : "))
# nombre2 = float(input("veuillez entrer un  deuxieme nombres : "))
# # choix des operations de l'utilisateur 
# print("choisir une operation")
# print("-, soustraction")
# print("*, Multiplication")
# print("/, Division")
# print("+, somme")
# operation =input("l'operation!")
# if operation== "+":
#     print("resultat = ",nombre1+nombre2)
# elif operation=="-":
#       print("resultat = ",nombre1-nombre2)
# elif operation=="*":
#       print("resultat = ",nombre1*nombre2)
# elif operation=="/":
#       if nombre2 !=0:
#              print("resultat = ",nombre1/nombre2)
#       else:
#             print("division invalide ")
# else:
#       print("operateur invalide !")
# contenu = [1, 2, 3, 4, 5]
# contenu.extend([10, 40,565])
# print(contenu)
# container = ["orange", "fruts", "pomme", "citroen", "raisin"]
# container.remove("pomme")
# print(container)
# ajout = ["pere", "mere", "zokou"]
# ajout.append("amour")
# print(ajout)
# object = ["user1", 
#           "user2", 
#           "user3",
#           "user4", 
#           "user5", 
#           "user6" 
#           ]
# print(object[0:-1])    

# listes_des_employes =" je suis un grand dev full-stak "
    
# listes_des_employes= listes_des_employes.split()
# print(listes_des_employes)
# taches = []
# print("Ajouter Une Tache")
# while True:
#  print("1.Ajouter Une Tache")
#  print("2.voir Les Taches")
#  print("3.Quitter")
#  choices = input("veuillez entrer une option ou un choix : ")
#  if choices =="1":
#   tache = input("Entrez une nouvelle Taches :")
#   taches.append(tache)
#   print("la tache a eté bien ajoutée :!")
#  if choices == "2":
#   for i in taches :
#    print(i)
#  elif choices  == "3": 
#     print("Au revoir !")
#     break
# op = open("/home/imac-p04/Bureau/essaie_Python/fichier.txt")
# contenu = op.read()
# print(contenu)
# op.close()

# chemin = "/home/imac-p04/Bureau/essaie_Python/essaie.py"
# with open(chemin, "r") as f:
#  contenu = f.read()
#  print("debut")
#  print(contenu)
#  print("fin")
# import random
# a ==2 
# genere = random.randint(1,11)
# if genere > 5 :
#     a =="salut"
# elif genere ==5:
#   a== []

# else:
#    a == 1000
# if genere > 5 :
   
#    print("c'est un string")
# elif genere ==5 :
#    print("c'est hello")
# elif genere == 1000 :
#    print("c'est un bingo")
# from pathlib import Path
# my_dir = Path("fichier.txt")
# print(my_dir.suffix)
# #  commentaire 
# from pathlib import Path
# name = input("entre un fichier")

my_dictionnaire = {
    "nom":"doumbia",
    "age":"25 ans ",
    "ville": " Abidjan",
    "sexe":"masculin",
    "profession":"diplomate"
}
my_dictionnaire ["dev"]="fullstrack" 
# ajouter un element
my_dictionnaire["age"]= "26 ans "
# supprimer
del my_dictionnaire["nom"]
print(my_dictionnaire)
# parcourir une liste 
for i in my_dictionnaire:
    print(i)