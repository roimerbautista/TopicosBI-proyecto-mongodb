"""Conexión a MongoDB local o Atlas según MONGODB_DESTINO."""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

RAIZ = Path(__file__).resolve().parent.parent
load_dotenv(RAIZ / ".env")

# Evita errores con tildes y emojis en la consola de Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

VARIABLES = {"local": "MONGODB_URI", "atlas": "MONGODB_URI_ATLAS"}
DESTINO = os.getenv("MONGODB_DESTINO", "local").strip().lower()
DB_NAME = os.getenv("MONGODB_NAME", "biblioteca27")

if DESTINO not in VARIABLES:
    raise SystemExit(f"MONGODB_DESTINO debe ser 'local' o 'atlas', no '{DESTINO}'")

MONGO_URI = os.getenv(VARIABLES[DESTINO])
if not MONGO_URI or "<" in MONGO_URI:
    raise SystemExit(f"Completa {VARIABLES[DESTINO]} en el archivo .env")

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=15000)
db = client[DB_NAME]

if __name__ == "__main__":
    client.admin.command("ping")
    nombre = "MongoDB Atlas" if DESTINO == "atlas" else "MongoDB Localhost"
    print(f"✅ Conectado a {nombre}")
    print("Versión del servidor:", client.server_info()["version"])
    print("Base de datos:", DB_NAME)
    print("Colecciones existentes:", sorted(db.list_collection_names()))
