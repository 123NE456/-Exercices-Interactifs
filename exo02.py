#  Exercice 2 : Petit jeu de devinette

# Le programme choisit un nombre aléatoire entre 1 et 100.
# Le joueur a 5 essais pour deviner le nombre.
# Après chaque essai, le programme indique si le nombre à deviner est plus grand ou plus petit que la proposition du joueur.
# Si le joueur trouve le nombre, il gagne et le programme s'arrête.
# Si le joueur n'a plus d'essais, il perd et le programme affiche le nombre
# On pourra utiliser la bibliothèque random pour choisir le nombre aléatoirement.
# On pourra utiliser la fonction random.randint pour choisir un nombre aléatoire dans une plage donnée.
# On pourra utiliser une boucle for pour gérer les essais du joueur.
# On pourra utiliser une structure conditionnelle if/elif/else pour comparer la proposition du joueur avec le nombre à deviner. 

import random

def jouer():
    nombre_secret = random.randint(1, 101)
    essais_max = 6

    print("Essayer si vous pouvez de devinez le nombre entre 1 et 101 ! Vous avez", essais_max, "essais.")
    print("Bonne chance a vous !!!")

    for tentative in range(1, essais_max + 1):
        try:
            proposition = int(input(f"Essai {tentative} : "))
        except ValueError:
            print("Veuillez entrer un nombre valide.")
            continue

        if proposition == nombre_secret:
            print("Félicitation ! Vous avez trouvé le nombre en", tentative, "essai(s) !")
            print("Continuez comme ca vous etes un champion !!!")
            break
        elif proposition < nombre_secret:
            print("Trop petit visez mieux !")
        else:
            print("Trop grand n'allez plus trop loin !")
    else:
        print("Dommage vous avez perdu... Le nombre était :", nombre_secret)

jouer()



