"""Las pruebas usan una base propia por proceso para no tocar biblioteca27."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
BASE = f"biblioteca27_test_{os.getpid()}"
os.environ["MONGODB_NAME"] = BASE
os.environ["MONGODB_DESTINO"] = "local"
sys.path.insert(0, str(RAIZ / "notebook"))


@pytest.fixture
def ejecutar():
    def _ejecutar(script, *args):
        r = subprocess.run([sys.executable, str(RAIZ / "notebook" / script), *args],
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, r.stdout + r.stderr
        return r.stdout
    return _ejecutar


@pytest.fixture
def db(ejecutar):
    """Base recién cargada en cada prueba; se elimina al terminar."""
    ejecutar("inserts.py", "--reiniciar")
    from connect import client, db as base
    assert base.name == BASE
    yield base
    client.drop_database(BASE)
