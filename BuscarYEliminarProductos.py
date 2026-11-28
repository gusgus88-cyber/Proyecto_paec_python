import os

NOMBRE_ARCHIVO = "productos.txt"

def localizar_archivo():
    carpeta_script = os.path.dirname(os.path.abspath(__file__))
    carpeta_actual = os.getcwd()
    candidatos = [
        os.path.join(carpeta_actual, NOMBRE_ARCHIVO),
        os.path.join(carpeta_script, NOMBRE_ARCHIVO),
        os.path.join(carpeta_actual, NOMBRE_ARCHIVO + ".txt"),
        os.path.join(carpeta_script, NOMBRE_ARCHIVO + ".txt"),
    ]
    for ruta in candidatos:
        if os.path.isfile(ruta):
            return ruta
    print("\nNo se encontró el archivo productos.txt.")
    print(f"  Carpeta actual: {carpeta_actual}")
    print(f"  Carpeta script: {carpeta_script}")
    return None

RUTA_ARCHIVO = localizar_archivo()

def leer_productos():
    if RUTA_ARCHIVO is None:
        return []
    productos = []
    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea:
                datos = linea.split(",")
                if len(datos) == 5:
                    try:
                        productos.append({
                            "id": int(datos[0]),
                            "producto": datos[1],
                            "categoria": datos[2],
                            "precio": float(datos[3]),
                            "existencia": int(datos[4])
                        })
                    except ValueError:
                        continue
    return productos

def guardar_productos(productos):
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        for p in productos:
            archivo.write(f"{p['id']},{p['producto']},{p['categoria']},{p['precio']},{p['existencia']}\n")

def mostrar_producto(p):
    print("-" * 40)
    print(f"ID:         {p['id']}")
    print(f"Producto:   {p['producto']}")
    print(f"Categoría:  {p['categoria']}")
    print(f"Precio:     {p['precio']}")
    print(f"Existencia: {p['existencia']}")
    print("-" * 40)

def buscar_por_id(productos):
    try:
        id_buscar = int(input("Ingrese el ID a buscar: "))
    except ValueError:
        print("ID inválido.")
        return []
    return [p for p in productos if p["id"] == id_buscar]

def buscar_por_nombre(productos):
    nombre = input("Ingrese el nombre (o parte) a buscar: ").strip().lower()
    if not nombre:
        print("Debe ingresar un nombre.")
        return []
    return [p for p in productos if nombre in p["producto"].lower()]

def eliminar_producto():
    productos = leer_productos()
    if not productos:
        print("No hay productos registrados.")
        return

    print("\n=== BUSCAR Y ELIMINAR PRODUCTO ===")
    print("1. Buscar por ID")
    print("2. Buscar por nombre")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        encontrados = buscar_por_id(productos)
    elif opcion == "2":
        encontrados = buscar_por_nombre(productos)
    else:
        print("Opción inválida.")
        return

    if not encontrados:
        print("No se encontraron productos con ese criterio.")
        return

    print(f"\nSe encontraron {len(encontrados)} coincidencia(s):")
    for p in encontrados:
        mostrar_producto(p)

    try:
        id_eliminar = int(input("Ingrese el ID exacto del producto a eliminar (0 para cancelar): "))
    except ValueError:
        print("ID inválido. Operación cancelada.")
        return

    if id_eliminar == 0:
        print("Operación cancelada.")
        return

    producto_a_eliminar = next((p for p in encontrados if p["id"] == id_eliminar), None)
    if producto_a_eliminar is None:
        print(f"El ID {id_eliminar} no coincide con ninguna de las coincidencias mostradas. No se eliminó nada.")
        return

    confirmacion = input(
        f"¿Eliminar permanentemente '{producto_a_eliminar['producto']}' (ID {id_eliminar})? (s/n): "
    ).strip().lower()
    if confirmacion != "s":
        print("Operación cancelada.")
        return

    productos_filtrados = [p for p in productos if p["id"] != id_eliminar]
    guardar_productos(productos_filtrados)
    print(f"Producto con ID {id_eliminar} eliminado correctamente de {NOMBRE_ARCHIVO}.")

def main():
    if RUTA_ARCHIVO is None:
        print("No se puede continuar sin el archivo productos.txt.")
        return

    print(f"Archivo en: {RUTA_ARCHIVO}")
    print(f"Productos actuales: {len(leer_productos())}")

    while True:
        print("\n=== MENÚ ===")
        print("1. Buscar y eliminar producto")
        print("2. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            eliminar_producto()
        elif opcion == "2":
            print("Saliendo del programa.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()
    
   #A3_buscar y eliminar productos
   #Profesor Rodrigo Inzunsa Manjarrez
   #Rodrigo Arturo Rubio Diaz
   #Cesar Ignacio Reyes Hernandez
   #Viviana Madera Gutierrez
   #Hector Oswaldo Sanchez Nava
   #Gustavo Alejandro Ibarra Vega
   #Nereyda Sanchez Valenzuela