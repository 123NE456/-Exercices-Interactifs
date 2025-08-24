# Exercice 1 : Petit programme de génération de mot de passe


#  Le programme demande la longueur du mot de passe à générer
# et indique si le mot de passe est trop court, moyen ou bien long et parfait.
#  Le programme génère ensuite un mot de passe aléatoire de la longueur demandée
# et indique s'il manque des types de caractères (minuscules, majuscules, chiffres, symboles).  
# On pourra utiliser la bibliothèque string pour obtenir les listes de caractères.
# On pourra utiliser la bibliothèque random pour choisir les caractères aléatoirement.
# On pourra utiliser la fonction random.choice pour choisir un caractère aléatoirement dans une liste.


import random
import string

def generer_mdp():
    try:
        longueur = int(input("Entrez la longueur souhaitée du mot de passe : "))
    except ValueError:
        print("Erreur : la longueur doit être un nombre entier.")
        return

    if longueur < 5:
        print("Mot de passe trop court.")
    elif 5 <= longueur < 8:
        print("Mot de passe moyen.")
    elif longueur >= 8:
        print("Mot de passe bien long et parfait.")

    # Choix des types de caractères
    minuscule = string.ascii_lowercase
    majuscule = string.ascii_uppercase
    chiffres = string.digits
    symboles = string.punctuation

    # On combine les types activés
    caracteres = minuscule + majuscule + chiffres + symboles

    if longueur < 4:
        print("Erreur : la longueur est trop faible pour générer un mot de passe sécurisé.")
        return

    # Génération du mot de passe
    # _ ici désigne une variable jetable (qui ne sera pas utilisée)
    # meme si c'est une variable, on peut l'utiliser dans une boucle for ou une compréhension de liste pour répéter une action un certain nombre de fois
    # on utilise ''.join pour concaténer les caractères choisis aléatoirement en une seule chaîne de caractères

    # Exemple avec une boucle for
    # for i in range(3):
    #   print(i)
    # pareil avec une variable jetable
    # for _ in range(3):
    #   print("Bonjour")



    mdp = ''.join(random.choice(caracteres) for _ in range(longueur))
    print("Mot de passe généré :", mdp)

# ici on vérifie que le mot de passe contient au moins une minuscule, une majuscule, un chiffre et un symbole
# if not any(c in minuscule for c in mdp):
# signifie "si aucune lettre minuscule n'est présente dans le mot de passe" 
# any(c in minuscule for c in mdp) renvoie True si au moins une lettre minuscule est présente dans mdp, et False sinon
# on fait pareil pour les majuscules, les chiffres et les symboles


    # Vérifications
    if not any(c in minuscule for c in mdp):
        print("Attention : pas de lettre minuscule dans le mot de passe.")
    if not any(c in majuscule for c in mdp):
        print("Attention : pas de lettre majuscule dans le mot de passe.")
    if not any(c in chiffres for c in mdp):
        print("Attention : pas de chiffre dans le mot de passe.")
    if not any(c in symboles for c in mdp):
        print("Attention : pas de symbole dans le mot de passe.")



# Test de la fonction
generer_mdp()
