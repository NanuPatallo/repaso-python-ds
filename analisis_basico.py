
# ==========================================
# PRACTICA DE PYTHON - DATA SCIENCE
# ==========================================


# TAREA 1: DEFINICION DE VARIABLES

# Guardamos los datos de un producto
producto = "Notebook Lenovo"
precio_producto = 850000.0
cantidad_stock = 12
tiene_descuento = True

# Mostramos la informacion del producto
print("=== INFORMACION DEL PRODUCTO ===")
print(f"Producto: {producto}")
print(f"Precio: ${precio_producto}")
print(f"Stock: {cantidad_stock}")
print(f"Tiene descuento: {tiene_descuento}")


# TAREA 2: LOGICA DE NEGOCIOS: LISTAS, BUCLES Y CONDICIONALES

# Creamos una lista con cinco precios
precios = [50, 120, 85, 250, 100]

# Recorremos la lista y clasificamos los precios
print("\n=== CLASIFICACION DE PRECIOS ===")

for precio in precios:
    if precio > 100:
        print(f"${precio}: Caro")
    else:
        print(f"${precio}: Económico")


# TAREA 3: ESTRUCTURA DE DATOS COMPLEJA: DICCIONARIOS

# Creamos un diccionario con productos y su stock
almacen = {
    "Notebook": 12,
    "Mouse": 25,
    "Teclado": 15,
    "Monitor": 8
}

# Agregamos un nuevo producto
almacen["Auriculares"] = 20

# Consultamos el stock de un producto
print("\n=== STOCK DEL ALMACEN ===")
print(f"Stock de Mouse: {almacen['Mouse']}")


# TAREA 4: MODULARIZACION CON FUNCIONES

# Definimos una funcion que recibe una lista de numeros
def resumen_estadistico(numeros):

    suma_total = sum(numeros)
    promedio = suma_total / len(numeros)
    cantidad_elementos = len(numeros)

    # Devolvemos los resultados en un diccionario
    resultado = {
        "suma_total": suma_total,
        "promedio": promedio,
        "cantidad_elementos": cantidad_elementos
    }

    return resultado


# Llamamos a la funcion con una lista de ejemplo
print("\n=== RESUMEN ESTADISTICO ===")

resultado = resumen_estadistico([10, 20, 30])

print(resultado)
