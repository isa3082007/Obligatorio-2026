import json
def cargar_productos():
    with open("dataset/productos.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    return datos["productos"]