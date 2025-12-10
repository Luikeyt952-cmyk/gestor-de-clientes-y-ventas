categorias = []

def agregar_categoria(id, nombre):
    categorias.append({"id": id, "nombre": nombre})

def listar_categorias():
    return categorias
