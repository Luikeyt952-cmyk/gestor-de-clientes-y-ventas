from carrito import Carrito

carrito = Carrito()

carrito.agregar("Resorte Sanson", 2)
carrito.agregar("Jebe Barra GL125", 3)

carrito.mostrar()

print(carrito.generar_boleta())
