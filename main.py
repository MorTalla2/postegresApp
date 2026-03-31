import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

# etablir une connection
connexion = psycopg2.connect(
    database=os.getenv("DB_NAME"),
    user= os.getenv("DB_USER"),
    password= os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_LOCALHOST"),
    port=os.getenv("DB_PORT")

)

# reation du curseur : sont but 
# 1 etablir la connection avec 
# 2 reer le curseur pour effectuer des requette sql
cur = connexion.cursor()

print("connection reussis")

# recuperation de la table
def read_all(connexion, cur):
    req = "select * from etudiants"
    cur.execute(req)
    rows = cur.fetchall()
    return rows


print(read_all(connexion, cur))

