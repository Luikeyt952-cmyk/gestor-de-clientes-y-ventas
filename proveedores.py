proveedores = []

def agregar_proveedor(id, nombre, telefono="", ruc=""):
    proveedores.append({
        "id": id,
        "nombre": nombre,
        "telefono": telefono,
        "ruc": ruc
    })

def listar_proveedores():
    return proveedores
