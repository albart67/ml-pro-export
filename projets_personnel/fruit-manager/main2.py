import streamlit as st  
from fruit_manager import *

st.title("Dasboard de la plantation 🍎🍌🍇")

inventaire = ouvrir_inventaire()
prix = ouvrir_prix()
tresorerie = ouvrir_tresorerie()

with st.sidebar:
    st.header("vendre des fruits")
    fruit_vendre = st.selectbox("Choisir un fruit à vendre", list(inventaire.keys()))
    quantite_vendre = st.number_input("Quantité à vendre", min_value=1, step=1)
    
    if st.button("Vendre"):
        result = vendre(inventaire, fruit_vendre, quantite_vendre, tresorerie, prix)
        if result:  # Vérifier que la vente a réussi
            inventaire, tresorerie = result
            ecriture_inventaire(inventaire)  # ✅ Sauvegarder l'inventaire
            ecriture_tresorerie(tresorerie)  # ✅ Sauvegarder la trésorerie
            st.rerun()  # Recharger l'application pour afficher les nouvelles valeurs
     
    st.header("Récolter des fruits")
    fruit_recolter = st.selectbox("Choisir un fruit à récolter", list(inventaire.keys()), key="recolter")
    quantite_recolter = st.number_input("Quantité à récolter", min_value=1, step=1, key="recolter_input") 
    
    if st.button("Récolter"):
        recolter(inventaire, fruit_recolter, quantite_recolter)
        ecriture_inventaire(inventaire)  # ✅ Sauvegarder l'inventaire
        st.rerun()  # Recharger l'application

st.header("Trésorerie actuelle")
st.metric(label="Trésorerie disponible (euros)", value=f"{tresorerie:.2f} €")

st.header("Inventaire des fruits")
st.table(inventaire)