import streamlit as st
import os

# Configuration de la page
st.set_page_config(page_title="App Docker Streamlit")

st.title("📦 Mon Casier Docker")

# Le chemin où on va stocker les fichiers (ce sera notre Volume)
DATA_FOLDER = "/data"

# On s'assure que le dossier existe
os.makedirs(DATA_FOLDER, exist_ok=True)

# Widget d'upload
uploaded_file = st.file_uploader("Dépose un fichier ici pour le sauvegarder")

if uploaded_file:
    # Sauvegarde du fichier dans le dossier /data
    file_path = os.path.join(DATA_FOLDER, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success(f"Fichier sauvegardé dans : {file_path}")

# Affichage du contenu du dossier pour prouver que ça reste
st.subheader("Fichiers présents dans le volume :")
files = os.listdir(DATA_FOLDER)
if files:
    for f in files:
        st.write(f"- 📄 {f}")
else:
    st.info("Le dossier est vide.")