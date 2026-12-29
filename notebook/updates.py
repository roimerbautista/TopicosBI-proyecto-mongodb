"""UPDATE: update_one, update_many, replace_one y bulk_write."""
from pymongo import UpdateOne

from connect import db

libros = db.libros

# update_one: aumentar en 1 el stock de un título
res = libros.update_one({"titulo": "Don Quijote"}, {"$inc": {"stock": 1}})
print("update_one   -> encontrados:", res.matched_count, "| modificados:", res.modified_count)

# update_many: agregar el campo 'disponible' a todos los documentos
res2 = libros.update_many({}, {"$set": {"disponible": True}})
print("update_many  -> encontrados:", res2.matched_count, "| modificados:", res2.modified_count)

# replace_one: reemplaza el documento completo y conserva solo el _id.
# Los campos que no están en 'nuevo' (stock, categorias, disponible) se pierden.
nuevo = {"titulo": "Don Quijote — edición nueva", "autor": "Cervantes", "anio": 1605}
res3 = libros.replace_one({"titulo": "Don Quijote"}, nuevo)
print("replace_one  -> encontrados:", res3.matched_count, "| modificados:", res3.modified_count)
print("Documento reemplazado:", libros.find_one({"titulo": nuevo["titulo"]}))

# bulk_write: varias actualizaciones en un solo viaje al servidor
operaciones = [
    UpdateOne({"titulo": "1984"}, {"$set": {"stock": 5}}),
    UpdateOne({"titulo": "Dune"}, {"$set": {"stock": 7}}),
    UpdateOne({"titulo": "El hobbit"}, {"$set": {"stock": 2}}),
]
res4 = libros.bulk_write(operaciones)
print("bulk_write   -> encontrados:", res4.matched_count, "| modificados:", res4.modified_count)
