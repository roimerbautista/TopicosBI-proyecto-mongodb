import subprocess
import sys

from conftest import RAIZ


def test_conexion(ejecutar):
    assert "Conectado a MongoDB Localhost" in ejecutar("connect.py")


def test_inserts_carga_28_libros_y_5_editores(db):
    assert db.libros.count_documents({}) == 28
    assert db.editores.count_documents({}) == 5


def test_inserts_no_duplica_al_repetir(db):
    r = subprocess.run([sys.executable, str(RAIZ / "notebook" / "inserts.py")], capture_output=True)
    assert r.returncode != 0
    assert db.libros.count_documents({}) == 28


def test_reads(db, ejecutar):
    assert "-> Dune" in ejecutar("reads.py")


def test_updates(db, ejecutar):
    ejecutar("updates.py")
    assert db.libros.count_documents({"titulo": "Don Quijote"}) == 0
    nuevo = db.libros.find_one({"titulo": "Don Quijote — edición nueva"})
    assert "stock" not in nuevo  # replace_one descarta los campos anteriores
    assert db.libros.find_one({"titulo": "1984"})["stock"] == 5
    assert db.libros.count_documents({"disponible": True}) == 27


def test_deletes_conserva_los_libros(db, ejecutar):
    ejecutar("deletes.py")
    assert db.libros.count_documents({}) == 28
    assert db.libros.count_documents({"autor": "Prueba"}) == 0
    assert "libros_temporal" not in db.list_collection_names()


def test_consultas_avanzadas(db, ejecutar):
    ejecutar("advanced_queries.py")
    titulos = {d["titulo"] for d in db.libros.find({"categorias": {"$all": ["novela", "historia"]}})}
    assert titulos == {"Los ríos profundos", "El mundo es ancho y ajeno"}
    assert db.libros.count_documents(
        {"reseñas": {"$elemMatch": {"usuario": "juan", "puntos": {"$gte": 4}}}}) == 2


def test_indices(db, ejecutar):
    salida = ejecutar("indexes_and_perf.py")
    assert "('COLLSCAN', 28)" in salida
    assert "('IXSCAN', 1)" in salida
    assert "rechazado" in salida
    indices = db.libros.index_information()
    assert "titulo_1" not in indices and indices["isbn_1"]["unique"]


def test_agregaciones(db, ejecutar):
    salida = ejecutar("aggregation_examples.py")
    assert "{'_id': 'Cien años de soledad', 'count': 2}" in salida
    assert "'editor_info': {'nombre': 'Losada'}" in salida
