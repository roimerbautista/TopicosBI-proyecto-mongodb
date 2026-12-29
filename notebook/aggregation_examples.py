"""Ejemplos con el pipeline de agregación."""
from connect import db

libros = db.libros


def mostrar(nombre, pipeline):
    print(f"\n--- {nombre} ---")
    for doc in libros.aggregate(pipeline):
        print("  ", doc)


mostrar("1) Libros por autor", [
    {"$group": {"_id": "$autor", "count": {"$sum": 1}}},
    {"$sort": {"count": -1, "_id": 1}},
])

mostrar("2) Libros por categoría ($unwind)", [
    {"$unwind": "$categorias"},
    {"$group": {"_id": "$categorias", "count": {"$sum": 1}}},
    {"$sort": {"count": -1, "_id": 1}},
])

mostrar("3) Libros con su editor ($lookup)", [
    {"$lookup": {
        "from": "editores",
        "localField": "editor_id",
        "foreignField": "_id",
        "as": "editor_info",
    }},
    {"$unwind": {"path": "$editor_info", "preserveNullAndEmptyArrays": True}},
    {"$project": {"titulo": 1, "editor_info.nombre": 1}},
])

# La guía usa 'categorias' en unos libros y 'generos' en otros: aquí se unen
mostrar("4) Temas uniendo 'categorias' y 'generos'", [
    {"$project": {"tema": {"$setUnion": [
        {"$ifNull": ["$categorias", []]}, {"$ifNull": ["$generos", []]}]}}},
    {"$unwind": "$tema"},
    {"$group": {"_id": "$tema", "count": {"$sum": 1}}},
    {"$sort": {"count": -1, "_id": 1}},
    {"$limit": 8},
])

mostrar("5) Títulos repetidos", [
    {"$group": {"_id": "$titulo", "count": {"$sum": 1}}},
    {"$match": {"count": {"$gt": 1}}},
])
