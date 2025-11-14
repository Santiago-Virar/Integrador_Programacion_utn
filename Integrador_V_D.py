import csv

# Cargar datos desde el archivo CSV

"""
# Esta función se encarga de abrir el archivo CSV y cargar todos los datos de los países.
# Lo que hace es leer cada fila del archivo y convertir los valores de población y superficie en números.
# Si el archivo no existe o hay un error, te avisa por consola.
"""

def cargar_datos_desde_csv(nombre_del_archivo):
    lista_de_paises = []

    try:
        with open(nombre_del_archivo, newline='', encoding='utf-8') as archivo_csv:
            lector = csv.DictReader(archivo_csv)

            for fila in lector:
                fila['poblacion'] = int(fila['poblacion'])
                fila['superficie'] = int(fila['superficie'])
                lista_de_paises.append(fila)

    except FileNotFoundError:
        print("No se encontró el archivo CSV. Verificá el nombre o la ubicación.")
    except Exception as error:
        print("Ocurrió un error al leer el archivo:", error)

    return lista_de_paises



# Buscar país por nombre

"""
# Acá buscamos países por nombre. Por ejemplo, si escribís "bra", te puede devolver "Brasil".
# Lo que hace es recorrer todos los países y ver si el nombre que pusiste está dentro del nombre del país.
# No importa si usás mayúsculas o minúsculas, porque lo compara en minúsculas.
"""

def buscar_pais_por_nombre(lista_de_paises, nombre_a_buscar):
    paises_encontrados = []

    for pais in lista_de_paises:
        if nombre_a_buscar.lower() in pais["nombre"].lower():
            paises_encontrados.append(pais)

    return paises_encontrados




# Filtrar países por continente

"""
# Esta función sirve para filtrar países por continente. Por ejemplo, si ponés "Asia", te muestra todos los países asiáticos.
# Recorre la lista y compara el continente de cada país con el que vos pusiste.
"""

def filtrar_por_continente(lista_de_paises, continente):
    paises_filtrados = []

    for pais in lista_de_paises:
        if pais["continente"].lower() == continente.lower():
            paises_filtrados.append(pais)

    return paises_filtrados



# Ordenar países por campo

"""
# Esta función ordena los países por el campo que vos elijas: nombre, población o superficie.
# También podés decir si querés que los ordene de mayor a menor (descendente) o al revés.
"""""

def ordenar_paises(lista_de_paises, campo, descendente=False):
    return sorted(lista_de_paises, key=lambda pais: pais[campo], reverse=descendente)



# Mostrar estadísticas

"""
# Acá se calculan estadísticas generales. Te dice cuál es el país más poblado, el menos poblado,
# el promedio de población y superficie, y cuántos países hay por continente.
# Es como un resumen para entender mejor los datos.
"""

def mostrar_estadisticas(lista_de_paises):
    if not lista_de_paises:
        print("No hay datos para mostrar estadísticas.")
        return

    pais_mayor_poblacion = max(lista_de_paises, key=lambda pais: pais["poblacion"])
    pais_menor_poblacion = min(lista_de_paises, key=lambda pais: pais["poblacion"])

    suma_poblacion = 0
    suma_superficie = 0
    continentes = {}

    for pais in lista_de_paises:
        suma_poblacion += pais["poblacion"]
        suma_superficie += pais["superficie"]

        nombre_continente = pais["continente"]
        if nombre_continente in continentes:
            continentes[nombre_continente] += 1
        else:
            continentes[nombre_continente] = 1

    promedio_poblacion = suma_poblacion // len(lista_de_paises)
    promedio_superficie = suma_superficie // len(lista_de_paises)

    print("\n=== ESTADÍSTICAS ===")
    print("País con mayor población:", pais_mayor_poblacion["nombre"], f"({pais_mayor_poblacion['poblacion']} hab)")
    print("País con menor población:", pais_menor_poblacion["nombre"], f"({pais_menor_poblacion['poblacion']} hab)")
    print("Promedio de población:", promedio_poblacion, "hab")
    print("Promedio de superficie:", promedio_superficie, "km²")
    print("Cantidad de países por continente:")
    for continente, cantidad in continentes.items():
        print(f"{continente}: {cantidad}")



# Mostrar países

"""
# Esta función muestra los datos de cada país en pantalla.
# Te imprime el nombre, continente, población y superficie de cada uno.
# Es útil para ver los resultados de búsquedas o filtros.
"""


def mostrar_paises(lista_de_paises):
    for pais in lista_de_paises:
        print(f"{pais['nombre']} - {pais['continente']} - {pais['poblacion']} hab - {pais['superficie']} km²")



# Menú principal

"""
# Este es el corazón del programa: el menú principal.
# Te muestra las opciones, espera que elijas una, y según lo que pongas, llama a la función correspondiente.
# Si ponés algo que no existe, te avisa que es inválido y vuelve a mostrar el menú.
"""

def menu_principal():
    nombre_archivo = "paises.csv"
    paises = cargar_datos_desde_csv(nombre_archivo)

    if not paises:
        return

    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Buscar país por nombre")
        print("2. Filtrar países por continente")
        print("3. Ordenar países por nombre")
        print("4. Ordenar países por población")
        print("5. Ordenar países por superficie")
        print("6. Mostrar estadísticas")
        print("7. Salir")

        opcion = input("Elegí una opción (1-7): ")

        if opcion == "1":
            nombre = input("Ingresá el nombre del país a buscar: ").strip()
            resultado = buscar_pais_por_nombre(paises, nombre)

            if resultado:
                mostrar_paises(resultado)
            else:
                print(f"\n No se encontró ningún país que coincida con '{nombre}'. Intentá con otro nombre.")

        elif opcion == "2":
            continente = input("Ingresá el nombre del continente: ").strip()
            resultado = filtrar_por_continente(paises, continente)

            if resultado:
                mostrar_paises(resultado)
            else:
                print(f"\n No se encontraron países en el continente '{continente}'. Verificá el nombre.")

        elif opcion == "3":
            resultado = ordenar_paises(paises, "nombre")
            mostrar_paises(resultado)

        elif opcion == "4":
            resultado = ordenar_paises(paises, "poblacion", descendente=True)
            mostrar_paises(resultado)

        elif opcion == "5":
            print("\n¿Querés ordenar por superficie de mayor a menor o de menor a mayor?")
            print("1. Mayor a menor (descendente)")
            print("2. Menor a mayor (ascendente)")
            orden = input("Elegí una opción (1 o 2): ")

            if orden == "1":
                resultado = ordenar_paises(paises, "superficie", descendente=True)
                mostrar_paises(resultado)
            elif orden == "2":
                resultado = ordenar_paises(paises, "superficie", descendente=False) 
                mostrar_paises(resultado)
            else:
                print("\n No se ingresó una opción válida. Por favor, elegí 1 o 2. ❌")


        elif opcion == "6":
            mostrar_estadisticas(paises)

        elif opcion == "7":
            print("¡Gracias por usar el programa!")
            break

        else:
            print("\n No se ingresó una opción válida. Por favor, elegí un número del 1 al 7. ❌")

# Ejecutar el programa
menu_principal()