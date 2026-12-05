import json
import os

DATA_DIR = "data"
PRIX_PATH = os.path.join(DATA_DIR, "prix.json")
INVENTAIRE_PATH = os.path.join(DATA_DIR, "inventaire.json")
TRESORERIE_PATH = os.path.join(DATA_DIR, "tresorerie.txt")

def ouvrir_prix(path = PRIX_PATH):   
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        prix_default = {
                "bananes": 6,
                "mangues": 2,
                "ananas": 4,
                "noix de coco": 5,
                "papayes": 2
        },   
        with open(path, 'w', encoding = 'utf-8') as fichier:
            json.dump(prix_default, fichier, ensure_ascii=False, indent=4)        
    with open(path, 'r', encoding = 'utf-8') as fichier:
        return json.load(fichier)
    

def ouvrir_inventaire(path = INVENTAIRE_PATH):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            inventaire_default = {
                    "bananes": 120,
                    "mangues": 85,
                    "ananas": 45,
                    "noix de coco": 60,
                    "papayes": 30
            },   
            with open(path, 'w', encoding = 'utf-8') as fichier:
                json.dump(inventaire_default, fichier, ensure_ascii=False, indent=4)        
        with open(path, 'r', encoding = 'utf-8') as fichier:
            return json.load(fichier)

def ecriture_inventaire(inventaire, path="data/inventaire.json"):
    with open(path, 'w', encoding='utf-8') as fichier:
        json.dump(inventaire, fichier,ensure_ascii=False, indent=4)

def ouvrir_tresorerie(path=TRESORERIE_PATH):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8') as fichier:
            json.dump(1000.0, fichier)  # Initialiser avec 1000 euros
    with open(path, 'r', encoding='utf-8') as fichier:
        return json.load(fichier)

def ecriture_tresorerie(tresorerie, path="data/tresorerie.txt"):
    with open(path, 'w', encoding='utf-8') as fichier:
        json.dump(tresorerie, fichier, ensure_ascii=False, indent=4)


# def ouvrir_tresorerie(path="data/tresorerie.txt"):
#     with open(path, 'r', encoding='utf-8') as fichier:
#         tresorerie = json.load(fichier)
#     return tresorerie

# def ecriture_tresorerie(tresorerie, path="data/tresorerie.txt"):
#     with open(path, 'w', encoding='utf-8') as fichier:
#         json.dump(tresorerie, fichier, ensure_ascii=False, indent=4)

def afficher_tresorerie(tresorerie):
    print(f"\n Trésorerie actuelle : {tresorerie:.2f} euros")

def afficher_inventaire(inventaire):
    print("Inventaire des fruits :")
    for fruit, quantite in inventaire.items():
        print(f" - {fruit.capitalize()} : {quantite} unités")

def recolter(inventaire, fruit, quantite):
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite
    print(f"\n Recolte {quantite} {fruit} supplémentaires")  

def vendre(inventaire, fruit, quantite, tresorerie, prix):
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        tresorerie += quantite * prix.get(fruit, 0)  # Supposons que chaque fruit se vend à 1 euros
        print(f"\n Vente de {quantite} {fruit} !")
        return (inventaire, tresorerie)
    else:
        print(f"\n Stock insuffisant pour vendre {quantite} {fruit} unites")

if __name__ == "__main__":
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)
    prix = ouvrir_prix()    

    recolter(inventaire, "bananes", 20)
    inventaire, tresorerie = vendre(inventaire, "bananes", 2, tresorerie, prix) 

    ecriture_inventaire(inventaire)
    ecriture_tresorerie(tresorerie)

