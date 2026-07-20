from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def ejecutar_menu():
    # Instanciamos el servicio único del restaurante
    servicio_restaurante = Restaurante()

    while True:
        print("\n========================================")
        print("         SISTEMA DE RESTAURANTE")
        print("========================================")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Buscar producto")
        print("----------------------------------------")
        print("4. Registrar cliente")
        print("5. Listar clientes")
        print("6. Buscar cliente")
        print("----------------------------------------")
        print("7. Salir")
        print("========================================")
        
        opcion = input("Seleccione una opción (1-7): ").strip()

        try:
            if opcion == "1":
                print("\n--- Registrar Producto ---")
                nombre = input("Nombre del producto: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                
                # Se crea el objeto dinámicamente con los datos del usuario
                nuevo_producto = Producto(nombre, categoria, precio)
                servicio_restaurante.registrar_producto(nuevo_producto)
                print("¡Producto registrado con éxito!")

            elif opcion == "2":
                print("\n--- Lista de Productos ---")
                productos = servicio_restaurante.listar_productos()
                if not productos:
                    print("No hay productos registrados.")
                else:
                    for prod in productos:
                        print(prod.mostrar_informacion())

            elif opcion == "3":
                print("\n--- Buscar Producto ---")
                nombre_busqueda = input("Ingrese el nombre del producto a buscar: ")
                encontrado = servicio_restaurante.buscar_producto(nombre_busqueda)
                if encontrado:
                    print(f"\nEncontrado -> {encontrado.mostrar_informacion()}")
                else:
                    print("El producto no está registrado.")

            elif opcion == "4":
                print("\n--- Registrar Cliente ---")
                id_cliente = input("ID o Cédula del cliente: ").strip()
                if not id_cliente:
                    print("Error: El ID no puede estar vacío.")
                    continue
                nombre = input("Nombre: ")
                correo = input("Correo: ")
                
                # Se crea el objeto Cliente usando la Dataclass
                nuevo_cliente = Cliente(nombre, correo, id_cliente)
                servicio_restaurante.registrar_cliente(nuevo_cliente)
                print("¡Cliente registrado con éxito!")

            elif opcion == "5":
                print("\n--- Lista de Clientes ---")
                clientes = servicio_restaurante.listar_clientes()
                if not clientes:
                    print("No hay clientes registrados.")
                else:
                    for cli in clientes:
                        print(cli.mostrar_informacion())

            elif opcion == "6":
                print("\n--- Buscar Cliente ---")
                id_busqueda = input("Ingrese el ID del cliente a buscar: ")
                encontrado = servicio_restaurante.buscar_cliente(id_busqueda)
                if encontrado:
                    print(f"\nEncontrado -> {encontrado.mostrar_informacion()}")
                else:
                    print("El cliente no está registrado.")

            elif opcion == "7":
                print("\nSaliendo del sistema... ¡Buen día!")
                break
            else:
                print("Opción inválida. Elige un número del 1 al 7.")

        except ValueError as e:
            # Captura errores si meten letras en el precio o campos vacíos
            print(f"\n[ERROR]: {e}")

if __name__ == "__main__":
    ejecutar_menu()