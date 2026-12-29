# 📚 biblioteca27: MongoDB y MongoDB Atlas con Python

![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![MongoDB 8.0](https://img.shields.io/badge/MongoDB-8.0-167D55?style=flat-square&logo=mongodb&logoColor=white)
![pytest: 9 pruebas](https://img.shields.io/badge/pytest-9%20pruebas-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-SUCCESS-167D55?style=flat-square&logo=jenkins&logoColor=white)

Laboratorio 6 de Tópicos BI. Una biblioteca de 28 libros y 5 editores para practicar conexión, CRUD, consultas avanzadas, índices y agregaciones con `pymongo`. Los mismos scripts funcionan en MongoDB local y en Atlas.

**Autor:** [Juan Roimer Bautista Huingo](https://github.com/roimerbautista) · Universidad Nacional de Cajamarca

## 🚀 Ejecución rápida

Necesitas Python 3.12 y MongoDB en `localhost:27017`. En PowerShell:

```powershell
git clone https://github.com/roimerbautista/TopicosBI-proyecto-mongodb.git
cd TopicosBI-proyecto-mongodb
py -3.12 -m venv myenv
.\myenv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python notebook/connect.py
python notebook/inserts.py
```

Con los datos cargados, ejecuta los demás scripts en el orden de la tabla siguiente. Para volver al estado inicial usa `python notebook/inserts.py --reiniciar`, que borra y recarga las colecciones `libros` y `editores`.

**Para usar Atlas**, escribe tu cadena de conexión en `MONGODB_URI_ATLAS` y cambia `MONGODB_DESTINO=atlas` en `.env`. Tu IP debe estar autorizada en *Network Access*. El archivo `.env` está excluido de Git.

## 🔄 Fases y evidencias

| Fase | Archivo | Qué se practica | Resultado | Commit |
|:---:|---|---|---|---|
| 1 | [requirements.txt](requirements.txt) | Entorno, dependencias y `.gitignore` | Repositorio listo | [Captura](evidencias/git/commit-01.png) |
| 2 | [connect.py](notebook/connect.py) | Conexión según el destino | [Local](evidencias/terminal/02-conexion-local.png) · [Atlas](evidencias/terminal/02-conexion-atlas.png) | [Captura](evidencias/git/commit-02.png) |
| 3 | [inserts.py](notebook/inserts.py) | `insert_one`, `insert_many` y carga de [JSON](data/sample_data.json) | [28 libros y 5 editores](evidencias/terminal/03-inserts.png) | [Captura](evidencias/git/commit-03.png) |
| 4 | [reads.py](notebook/reads.py) | `find`, `$gte` y `ObjectId` | [Consultas](evidencias/terminal/04-reads.png) | [Captura](evidencias/git/commit-04.png) |
| 5 | [updates.py](notebook/updates.py) | `update_one`, `update_many`, `replace_one`, `bulk_write` | [Cambios](evidencias/terminal/05-updates.png) | [Captura](evidencias/git/commit-05.png) |
| 6 | [deletes.py](notebook/deletes.py) | `delete_one`, `delete_many` y vaciado | [Eliminaciones](evidencias/terminal/06-deletes.png) | [Captura](evidencias/git/commit-06.png) |
| 7 | [advanced_queries.py](notebook/advanced_queries.py) | Operadores lógicos, arrays, subdocumentos y orden | [Resultados](evidencias/terminal/07-consultas-avanzadas.png) | [Captura](evidencias/git/commit-07.png) |
| 8 | [indexes_and_perf.py](notebook/indexes_and_perf.py) | Índices y `explain()` | [Comparación](evidencias/terminal/08-indices.png) | [Captura](evidencias/git/commit-08.png) |
| 9 | [aggregation_examples.py](notebook/aggregation_examples.py) | `$group`, `$unwind`, `$lookup` | [Agregaciones](evidencias/terminal/09-agregaciones.png) | [Captura](evidencias/git/commit-09.png) |
| 10 | [tutorial_mongodb.ipynb](notebook/tutorial_mongodb.ipynb) | Tutorial interactivo con pandas | [Notebook](evidencias/terminal/10-notebook.png) | [Captura](evidencias/git/commit-10.png) |
| 11 | [Jenkinsfile](Jenkinsfile) y [tests](tests/test_biblioteca.py) | Pruebas e integración continua | [9 pruebas superadas](evidencias/terminal/11-pruebas.png) | [Captura](evidencias/git/commit-11.png) |
| 12 | [README.md](README.md) | Resultados y evidencias | Este documento | [Captura](evidencias/git/commit-12.png) |

## 📊 Qué muestran los datos

- **El índice evita recorrer la colección.** Buscar *Dune* por título examina 28 documentos sin índice (`COLLSCAN`) y solo 1 con índice (`IXSCAN`).
- **Ciencia ficción es el tema más frecuente**, con 7 libros. Le siguen clásico y novela, con 6 cada uno.
- **Hay un título repetido.** *Cien años de soledad* aparece dos veces porque la guía lo inserta con `insert_one` y otra vez en la lista de 20 libros. Se conserva y se detecta con una agregación.
- **`replace_one` descarta lo que no se envía.** Tras reemplazar *Don Quijote*, el documento pierde `stock`, `categorias` y `disponible`.

## 🗄️ La misma base en local y en Atlas

| MongoDB local (Compass) | MongoDB Atlas |
|---|---|
| [![Documentos en Compass](evidencias/compass/compass-documentos.png)](evidencias/compass/compass-documentos.png) | [![Documentos en Atlas](evidencias/atlas/atlas-documentos.jpg)](evidencias/atlas/atlas-documentos.jpg) |
| [Índices](evidencias/compass/compass-indices.png) · [Filtro con `$all`](evidencias/compass/compass-filtro.png) | [Índices](evidencias/atlas/atlas-indices.jpg) |

Para repetir el filtro en Compass, pega esto en **Documents** y pulsa **Find**. Devuelve 2 libros.

```json
{ "categorias": { "$all": ["novela", "historia"] } }
```

## ✅ Pruebas y Jenkins

```powershell
pytest -v
```

Cada ejecución crea su propia base `biblioteca27_test_<proceso>` y la elimina al terminar, así que no toca `biblioteca27`.

El [Jenkinsfile](Jenkinsfile) instala las dependencias, ejecuta los ocho scripts sobre `biblioteca27_ci` y publica el resultado de las pruebas. El agente necesita `python3` con `venv` y acceso a MongoDB en `mongodb://mongo:27017`, el nombre del servicio en la red de Docker.

La [ejecución #2](evidencias/jenkins/02-build.jpg) terminó en **SUCCESS** en 22 segundos, con las 9 pruebas superadas sobre la [revisión `00f2763`](https://github.com/roimerbautista/TopicosBI-proyecto-mongodb/commit/00f2763). Se inició manualmente.

[![Etapas del pipeline en Jenkins, todas superadas](evidencias/jenkins/03-etapas.jpg)](evidencias/jenkins/03-etapas.jpg)

[Configuración del job](evidencias/jenkins/01-configuracion.jpg) · [Consola](evidencias/jenkins/04-consola.jpg) · [Resultado de las pruebas](evidencias/jenkins/05-pruebas.jpg)

## 🔧 Ajustes a la guía

| En la guía | En este proyecto | Motivo |
|---|---|---|
| `connect.py` lee `MONGO_URI` y `MONGO_DB` | Lee `MONGODB_URI` y `MONGODB_NAME` | Son los nombres definidos en `.env` |
| Una sola conexión | `MONGODB_DESTINO` elige local o Atlas | Usar los mismos scripts en ambos |
| `source myenv/Notebook/Activate` | `myenv\Scripts\Activate.ps1` | Ruta real del entorno en Windows |
| `delete_many({})` sobre `libros` | Se vacía una copia temporal | Conservar los datos para las demás fases |
| `pytest -q \|\| true` en Jenkins | `pytest -v` | Una prueba fallida debe detener el pipeline |
| `pandas==2.1.0`, `pymongo==4.3.0` | Versiones actuales fijadas | Compatibilidad con Python 3.12 y 3.13 |

Los ISBN y las reseñas de `sample_data.json` son ficticios.

## 📁 Estructura

```text
TopicosBI-proyecto-mongodb/
├── notebook/          Ocho scripts y el tutorial interactivo
├── data/              Libros y editores de muestra
├── tests/             Pruebas con pytest
├── evidencias/        Capturas de terminal, GitHub, Compass, Atlas y Jenkins
├── Jenkinsfile        Pipeline de integración continua
├── .env.example       Configuración sin credenciales
└── requirements.txt   Dependencias
```
