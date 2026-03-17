saisir_fichier = input("veuillez saisir le nom d'un fichier : ")
contenu = saisir_fichier.split(".")
print("l'extension du fichier est:","."+contenu[-1])
chemin = "/home/imac-p04/Bureau/essaie_Python/essaie.py"
with open(chemin, "w") as f:
 contenu = f.write()