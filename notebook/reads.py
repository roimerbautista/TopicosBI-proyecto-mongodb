"""READ: consultar documentos y filtros básicos."""
from bson.objectid import ObjectId

from connect import db

libros = db.libros

print("--- Todos los documentos ---")
for doc in libros.find():
    print(doc)

print("\n--- Libros de Gabriel García Márquez ---")
for doc in libros.find({"autor": "Gabriel García Márquez"}):
    print(doc["titulo"], doc["anio"])

print("\n--- Publicados desde 1950 ($gte) ---")
for doc in libros.find({"anio": {"$gte": 1950}}):
    print(doc["titulo"], doc["anio"])

print("\n--- Buscar por ObjectId ---")
ejemplo = libros.find_one({"titulo": "Dune"})
if ejemplo:
    encontrado = libros.find_one({"_id": ObjectId(str(ejemplo["_id"]))})
    print(encontrado["_id"], "->", encontrado["titulo"])
