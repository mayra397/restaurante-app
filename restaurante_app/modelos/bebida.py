from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str, envase: str) -> None:
        # OCP y LSP: Heredamos y extendemos sin romper el comportamiento base
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano: str = tamano
        self.envase: str = envase

    def mostrar_informacion(self) -> str:
        # Polimorfismo: Sobrescribimos el método agregando atributos específicos
        info_base = super().mostrar_informacion()
        return f"{info_base} | Tamaño: {self.tamano} | Envase: {self.envase}"from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str, envase: str) -> None:
        # OCP y LSP: Heredamos y extendemos sin romper el comportamiento base
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano: str = tamano
        self.envase: str = envase

    def mostrar_informacion(self) -> str:
        # Polimorfismo: Sobrescribimos el método agregando atributos específicos
        info_base = super().mostrar_informacion()
        return f"{info_base} | Tamaño: {self.tamano} | Envase: {self.envase}"