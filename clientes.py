clientes = []

def agregar_cliente(id, nombre, telefono="", direccion=""):
    clientes.append({
        "id": id,
        "nombre": nombre,
        "telefono": telefono,
        "direccion": direccion
    })

def listar_clientes():
    return clientes
