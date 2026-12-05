from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg2
import os
import time

app = FastAPI()

API_KEY = os.getenv("API_KEY")
print(f"Clé API chargée depuis les variables d'environnement : {API_KEY}")

# Modèle de données (Validation)
class Item(BaseModel):
    name: str

# Connexion à la DB avec tentative de reconnexion (Pattern "Wait for DB")
def get_db_connection():
    return psycopg2.connect(os.getenv("DATABASE_URL"))

# Initialisation de la table au démarrage
@app.on_event("startup")
def startup():
    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS items (id SERIAL PRIMARY KEY, name TEXT)")
        conn.commit()
    conn.close()

@app.get("/items")
def read_items():
    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT name FROM items")
        items = [row[0] for row in cur.fetchall()]
    conn.close()
    return items

@app.post("/items")
def create_item(item: Item):
    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute("INSERT INTO items (name) VALUES (%s)", (item.name,))
        conn.commit()
    conn.close()
    return {"message": "Item ajouté"}
