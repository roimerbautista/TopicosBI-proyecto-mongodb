"""Operadores lógicos, arrays, documentos embebidos, orden y conteo."""
from connect import db

libros = db.libros


def mostrar(nombre, cursor):
    docs = list(cursor)
    print(f"\n--- {nombre}: {len(docs)} resultado(s) ---")
    for doc in docs:
        print("  ", doc["titulo"], "|", doc["autor"], "|", doc["anio"])


print("===== OPERADORES LÓGICOS =====")
mostrar("$and implícito: Cervantes hasta 1615",
        libros.find({"autor": "Cervantes", "anio": {"$lte": 1615}}))
mostrar("$or: Cervantes o desde 2005",
        libros.find({"$or": [{"autor": "Cervantes"}, {"anio": {"$gte": 2005}}]}))
mostrar("$not: no publicados desde 1940",
        libros.find({"anio": {"$not": {"$gte": 1940}}}))
mostrar("$nor: ni anteriores a 1980 ni con stock 0",
        libros.find({"$nor": [{"anio": {"$lt": 1980}}, {"stock": 0}]}))

print("\n===== ARRAYS Y DOCUMENTOS EMBEBIDOS =====")
mostrar("$all: novela e historia",
        libros.find({"categorias": {"$all": ["novela", "historia"]}}))
mostrar("$size: exactamente 2 categorías",
        libros.find({"categorias": {"$size": 2}}))
mostrar("$elemMatch: reseña de juan con 4 puntos o más",
        libros.find({"reseñas": {"$elemMatch": {"usuario": "juan", "puntos": {"$gte": 4}}}}))
mostrar("Subdocumento: editor.nombre = Santillana",
        libros.find({"editor.nombre": "Santillana"}))
mostrar("$regex: títulos que empiezan con 'La '",
        libros.find({"titulo": {"$regex": "^La ", "$options": "i"}}))

print("\n===== ORDEN, SALTO, LÍMITE Y CONTEO =====")
mostrar("Por año descendente, salta 2 y toma 5",
        libros.find().sort([("anio", -1), ("titulo", 1)]).skip(2).limit(5))
print("\nPublicados desde 1900:", libros.count_documents({"anio": {"$gte": 1900}}))
