import json
import os


rep_local:str = os.path.dirname(__file__)

# Le standard n'est pas de déplace l'interprétateur Python, mais plutôt de crée un chemin absolu vers le fichier d'intérêt.
os.chdir(rep_local) # Fonctionnel, mais pas le standard.
chemin_fichier:str = f"{rep_local}\\produit_a_vendre.json" # Mieu
chemin_fichier:str = os.path.join(rep_local, "produit_a_vendre.json") # Parfait



# on ouvre un fichier avec "with open...."

# Façon 1 : .loads() et .dumps()
# Avec json.loads(). le S dans loadS() est pour string -> on doit d'abord lire le fichier.
with open(chemin_fichier, "r") as f_lu_json :
    fichier_lu:str = f_lu_json.read()
    produit:list[dict] = json.loads(fichier_lu) # ATTENTION ! J'ai dit que produit est une liste de dictionnaires. Est-ce bien le cas ?
                                                # Un fichier JSON peut être un dict ou une list... avec ou sans d'autres list/dict à l'intérieur


# Imprimer le prix du produit 


# Modifier le prix


# Pour écrire dans un fichier json,
#       on ouvre d'abord le fichier avec un "with open( ....."
#       on convertit l'objet Python en une chaine de caractères
#       on peut ensuite écrire le str dans le fichier.
chemin_fichier_ecrit:str = os.path.join(rep_local, "produit2.json") 
with open(chemin_fichier_ecrit, "w") as f_e :
       chaine_format_json:str = json.dumps(produit,indent=4)
       f_e.write(chaine_format_json)

print()





# Façon 2 : avec json.load() json.dump()
# Avec json.load() qui prend un objet correspondant à un fichier json
with open(chemin_fichier, "r") as f_lu_json :
    pass

with open(chemin_fichier_ecrit, "w") as f_e :
     pass
