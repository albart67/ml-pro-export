from fastapi import FastAPI, Query, Path
import math
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="Premiers pas avec FastAPI",
    description="API de démo",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
)   

@app.get("/")
def read_root():
    return {"message": "Bienvenue sut l'API fastAPI"}


@app.get("/sigmoid")
def sigmoid(x: float = Query(..., description="Valeur d'entrée pour la fonction Sigmoid"),
            precision: int = Query(4, ge=1, le=10, description="Nombre de décimales pour le résultat (entre 1 et 10)")):
    """Calcul de la fonction Sigmoid pour une valeur d'entrée donnée avec une précision spécifiée"""
    result = 1 / ( 1 + math.exp(-x))
    return {
        "input": x,
        "sigmoid": round(result, precision)
    }

@app.get("/items/{item_id}")
def get_item_by_id(item_id: int = Path(..., description="ID de l'item à récupérer", ge=1)):
    """Récupère un item par son ID"""
    return {"item_id": item_id, "name": f"Item {item_id}"}
    
