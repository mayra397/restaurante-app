from dataclasses import dataclass

@dataclass
class Cliente:
    """Clase que representa a un cliente del restaurante usando Dataclasses."""
    nombre: str
    correo: str
    id_cliente: str

    def mostrar_informacion(self):
        return f"ID: {self.id_cliente} | Cliente: {self.nombre} | Correo: {self.correo}"