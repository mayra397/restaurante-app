from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self._productos = []
        self._clientes = []

    def registrar_producto(self, producto):
        self._productos.append(producto)

    def listar_productos(self):
        return self._productos

    def buscar_producto(self, nombre):
        for prod in self._productos:
            if prod.nombre.lower() == nombre.strip().lower():
                return prod
        return None

    def registrar_cliente(self, cliente):
        self._clientes.append(cliente)

    def listar_clientes(self):
        return self._clientes

    def buscar_cliente(self, id_cliente):
        for cli in self._clientes:
            if cli.id_cliente.strip() == id_cliente.strip():
                return cli
        return None