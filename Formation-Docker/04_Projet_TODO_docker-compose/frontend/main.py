import streamlit as st
import requests
import os

st.title("🏗️ Architecture Microservices")

# Récupération de l'URL de l'API via variable d'environnement
# Si la variable n'est pas là, on met une valeur par défaut (utile pour le dev local hors docker)
API_URL = os.getenv("API_URL")

st.write(f"Connecté au backend : `{API_URL}`")

# Formulaire d'ajout
with st.form("my_form"):
    new_item = st.text_input("Ajouter une tâche")
    submitted = st.form_submit_button("Ajouter")
    
    if submitted and new_item:
        try:
            # Appel API (POST)
            response = requests.post(f"{API_URL}/items", json={"name": new_item})
            if response.status_code == 200:
                st.success("Ajouté avec succès !")
            else:
                st.error("Erreur côté serveur")
        except requests.exceptions.ConnectionError:
            st.error("Impossible de contacter l'API (Backend éteint ?)")

# Affichage de la liste
st.subheader("Liste des tâches (depuis la DB)")
if st.button("Rafraîchir"):
    try:
        # Appel API (GET)
        response = requests.get(f"{API_URL}/items")
        items = response.json()
        for item in items:
            st.write(f"- {item}")
    except Exception as e:
        st.error(f"Erreur de connexion : {e}")