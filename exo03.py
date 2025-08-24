# Exercice 3 : Calculatrice interactive avec gestion des erreurs et reprise

# Écrire une fonction calc() qui demande à l'utilisateur deux nombres et une opération (+, -, *, /).
# La fonction doit effectuer l'opération sur les deux nombres et afficher le résultat.
# La fonction doit gérer les erreurs suivantes :
# - Si l'utilisateur entre un nombre non valide, afficher un message d'erreur.
# - Si l'utilisateur entre une opération non valide, afficher un message d'erreur.
# - Si l'utilisateur tente de diviser par zéro, afficher un message d'erreur.
# Après chaque calcul, demander à l'utilisateur s'il souhaite faire un autre calcul.
# Si oui, recommencer le processus. Si non, afficher un message de fin et quitter le programme.




def calc():
    print("Bienvenue sur la calculatrice interactive !")

    try:
        nombre1 = int(input("Veuillez entrer le premier nombre : "))
        nombre2 = int(input("Veuillez entrer le deuxième nombre : "))
    except ValueError:
        print("Erreur !!! veuillez entrer des nombres valides s'il vous plait.")
        return

    operation = input("Veuillez choisir une opération (+, -, *, /) : ")

    if operation == "+":
        resultat = nombre1 + nombre2
    elif operation == "-":
        resultat = nombre1 - nombre2
    elif operation == "*":
        resultat = nombre1 * nombre2
    elif operation == "/":
        if nombre2 == 0:
            print(" Division par zéro interdite, Veillez essyez autre division .")
            return
        resultat = nombre1 / nombre2
    else:
        print("Opération non reconnue. Essayer des opérations parmi (+, -, *, /).")
        return

    print(f"Réponse : Le résultat de {nombre1} {operation} {nombre2} est donc : {resultat}")

calc()


def reprise_calc():
    while True:
        calc()
        again = input("Voulez-vous faire un autre calcul ? (oui/non) : ").strip().lower()
        # on utilise strip() pour enlever les espaces avant et après la réponse
        # on utilise lower() pour convertir la réponse en minuscules

        if again != "oui":
            print("Merci d'avoir utilisé la calculatrice. Au revoir et bonne continuation !")
            break
        else:
            print("Recommençons un nouveau calcul, c'est parti !!!")

reprise_calc()







