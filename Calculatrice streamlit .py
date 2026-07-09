import streamlit as st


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


st.set_page_config(page_title="Calculatrice", page_icon="🧮")

st.title("🧮 Calculatrice")

# Choix de l'opération
operation = st.selectbox(
    "Choisissez une opération",
    ["Addition", "Soustraction", "Multiplication", "Division"]
)

# Saisie des nombres (number_input gère déjà la validation du type)
nombre1 = st.number_input("Premier nombre", value=0.0, format="%f")
nombre2 = st.number_input("Deuxième nombre", value=0.0, format="%f")

if st.button("Calculer"):
    if operation == "Addition":
        resultat = addition(nombre1, nombre2)
    elif operation == "Soustraction":
        resultat = soustraction(nombre1, nombre2)
    elif operation == "Multiplication":
        resultat = multiplication(nombre1, nombre2)
    elif operation == "Division":
        resultat = division(nombre1, nombre2)

    st.success(f"Résultat : {resultat}")