"""DELETE: delete_one, delete_many y vaciado de una colección.

El borrado se practica con documentos creados aquí mismo y el vaciado con una
copia, para que la colección 'libros' siga disponible en los demás ejemplos.
"""
from connect import db

libros = db.libros
antes = libros.count_documents({})
print("Libros al inicio:", antes)

libros.insert_many([
    {"titulo": "Algún título", "autor": "Prueba", "anio": 2026, "stock": 1},
    {"titulo": "Agotado A", "autor": "Prueba", "anio": 2026, "stock": 0},
    {"titulo": "Agotado B", "autor": "Prueba", "anio": 2026, "stock": 0},
])
print("Con 3 libros de prueba:", libros.count_documents({}))

# delete_one: borra la primera coincidencia
res = libros.delete_one({"titulo": "Algún título"})
print("delete_one  -> eliminados:", res.deleted_count)

# delete_many: borra todos los que tienen stock <= 0
res2 = libros.delete_many({"stock": {"$lte": 0}})
print("delete_many -> eliminados:", res2.deleted_count)

# Vaciar una colección completa (sobre una copia creada con $out)
libros.aggregate([{"$out": "libros_temporal"}])
res3 = db.libros_temporal.delete_many({})
print("Vaciar copia libros_temporal -> eliminados:", res3.deleted_count)
db.libros_temporal.drop()

print("Libros al final:", libros.count_documents({}))
