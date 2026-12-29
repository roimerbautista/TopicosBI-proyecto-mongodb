"""Índices y rendimiento con explain()."""
from pymongo.errors import DuplicateKeyError

from connect import db

libros = db.libros


def plan(cursor):
    """Devuelve la etapa que lee los datos y los documentos examinados."""
    info = cursor.explain()
    etapa = info["queryPlanner"]["winningPlan"]
    while "inputStage" in etapa:
        etapa = etapa["inputStage"]
    return etapa["stage"], info["executionStats"]["totalDocsExamined"]


# Crear índices: simple, compuesto, multikey (array) y único
libros.create_index("titulo")
libros.create_index([("autor", 1), ("anio", -1)])
libros.create_index("categorias")
libros.create_index("isbn", unique=True, sparse=True)
print("Índices creados:", sorted(libros.index_information()))

# Comparar la misma consulta sin índice (orden natural) y con índice
filtro = {"titulo": "Dune"}
print("\nSin índice:", plan(libros.find(filtro).hint([("$natural", 1)])))
print("Con índice:", plan(libros.find(filtro)))

# El índice único rechaza un ISBN repetido
existente = libros.find_one({"isbn": {"$exists": True}})
if existente:
    try:
        libros.insert_one({"titulo": "Copia", "isbn": existente["isbn"]})
    except DuplicateKeyError:
        print("\nISBN repetido rechazado por el índice único:", existente["isbn"])

# Eliminar un índice y listar los que quedan
libros.drop_index("titulo_1")
print("\nÍndices después de eliminar titulo_1:")
for nombre, detalle in libros.index_information().items():
    print("  ", nombre, detalle["key"], "único" if detalle.get("unique") else "")
