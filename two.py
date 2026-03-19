livre = {
    "Titre":"my-baging",
    "Author":"as sorbr",
    "page":"37"
}
print(livre["Titre"])
utilisateur = {
    "nom": "Jean",
    "age": 22
}
utilisateur["ville"]= "abidjan"
utilisateur["age"]= "23"
del utilisateur["nom"]
print(utilisateur)
notes = {
    "math": 12,
    "anglais": 15,
    "info": 18
}
matiere = input("veuillez entrer une matiere svp :")
while matiere not in notes :
    print(" la matiere n'existe pas!, reesayez")
    matiere = input("Entrer la matiere svp!")
else:
    print("La note est ", notes[matiere])
stock = {
    "riz": 10,
    "huile": 5,
    "sucre": 8
}
product = input("entrer un produit :")
if  product in stock:
    print("Le produit Exist")
quantite = stock[product]
print("Quantite disponible", quantite)
achat = int(input(" combien de quantité voulez vous achetez ?"))
if achat <= quantite:
  quantite= quantite-achat
  print("achat effectué")
  print("le nouveau stock est",stock[product])
else:
   print("stock non trouve")