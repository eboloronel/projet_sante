def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Erreur : division par zéro impossible"
    return a / b


# Programme principal
def calculatrice():
    print("=== Calculatrice ===")
    print("1. Addition")
    print("2. Soustraction")
    print("3. Multiplication")
    print("4. Division")

    choix = input("Choisissez une opération (1/2/3/4) : ")
    nombre1 = float(input("Entrez le premier nombre : "))
    nombre2 = float(input("Entrez le deuxième nombre : "))

    if choix == "1":
        print("Résultat :", addition(nombre1, nombre2))
    elif choix == "2":
        print("Résultat :", soustraction(nombre1, nombre2))
    elif choix == "3":
        print("Résultat :", multiplication(nombre1, nombre2))
    elif choix == "4":
        print("Résultat :", division(nombre1, nombre2))
    else:
        print("Choix invalide")


calculatrice()