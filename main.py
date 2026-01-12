# --- 1. Importations ---
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

# --- 2. Création de l'application ---
app = FastAPI()

# --- 3. Configuration du CORS (Cross-Origin Resource Sharing) ---
# Ajout de l'origine de production (user1-appli1.bts-lp2i.fr)
origins = [
    "http://localhost:5500",
    "http://127.0.0.1:5500",
    "http://user1-appli1.bts-lp2i.fr",
]

# On ajoute le "middleware" CORS à notre application.
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 4. Définition des Routes (Endpoints) ---
# Route "Hello World" (pour le test initial)
@app.get("/")
def read_root():
    return {"Hello": "World"}

# Route de l'API (celle que notre dashboard va appeler)
@app.get("/api/status")
def get_api_status():
    
    # Rendre le statut de srv01 aléatoire
    status_possibles = ["En Ligne", "Hors Ligne"]
    statut_aleatoire_srv01 = random.choice(status_possibles)
    
    # Renvoyer la réponse avec la valeur aléatoire
    return {"srv01": statut_aleatoire_srv01, "cam01": "Éteinte"}