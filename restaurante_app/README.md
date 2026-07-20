# Sistema de Gestión de Restaurante (restaurante_app)

**Estudiante:** Mayra Vistin 
**Asignatura:** Programación Orientada a Objetos - Semana 7  

---

## 📝 Descripción del Sistema
Este sistema es una aplicación de consola modular diseñada en Python que simula la gestión interna de un restaurante. Permite administrar de forma dinámica un catálogo de productos y un registro de clientes mediante un menú interactivo. La información es capturada en tiempo real, validada y transformada en objetos que se almacenan en una capa de servicios.

## 📁 Estructura del Proyecto
El proyecto sigue una arquitectura limpia dividida por capas (Modelos, Servicios y Controladores/Vistas):

```text
aplicacion_restaurante/
├── modelos/
│   ├── __init__.py
│   ├── producto.py     # Clase Producto (Constructor Tradicional, @property, @setter)
│   └── cliente.py      # Clase Cliente (Uso de @dataclass)
├── servicios/
│   ├── __init__.py
│   └── restaurante.py  # Clase de servicio (Lógica de listas y búsquedas)
└── main.py             # Punto de entrada y menú interactivo de usuario