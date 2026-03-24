population = [
    "Doumbia",
    "Mohamed",
    "Teme",
    "oumar", 
    "yabre",
    "abdou rafiou"
]
with open("fichier.txt", "w+") as file:
    for i in population:
        file.write( i + "\n")
    file.close()