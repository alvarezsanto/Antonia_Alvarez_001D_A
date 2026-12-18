def validar_texto(texto):
    return len(texto.strip())>0
def validar_precio(precio_str):
    try:
        return int(precio_str)>0
    except ValueError:
        return False
def buscar_producto(codigo, diccionario):
    codigo_norm=codigo.strip().upper()
    for clave in diccionario:
        if clave.upper()==codigo_norm:
            return True
        return False
    
def obtener_clave_real(codigo, diccionario):
    codigo_norm=codigo.strip().upper()
    for clave in diccionario:
        if clave.upper()==codigo_norm:
            return clave
        return None
    
def stock_por_categoria(categoria, herramientas, bodega):
    cat_normal=categoria.strip().lower()
    total=0
    for codigo, datos in herramientas.items():
        if datos[1].strip().lower()==cat_normal:
            if codigo in bodega:
                total+=bodega[codigo], [1]
    print(f"EL total disponible de stock es: {total}")

def busqueda_precio_rango(min_p, max_p, herramientas, bodega):
    resultados=[]
    for codigo, datos_inv in bodega.items():
        precio=datos_inv[0]
        stock=datos_inv[1]
        if min_p<=precio<=max_p and stock > 0 and codigo in herramientas:
            nombre=herramientas[codigo][0]
            resultados.append(f"{nombre}=={codigo}")

    if resultados:
        resultados.sort()
        print("Productos encontrados: ", resultados)
    else:
        print("No hay productos en ese rango de precio.")

def actualizar_stock(codigo, nuevo_stock, bodega):
    if buscar_producto(codigo, bodega):
        clave_real=obtener_clave_real(codigo, bodega)
        bodega[clave_real][1]=nuevo_stock
        return True
    return False

def agregar_herramienta(codigo, nombre, categoria, precio, stock, herramientas, bodega):
    if buscar_producto(codigo, herramientas):
        return False
    codigo_limpio=codigo.strip().upper()
    herramientas[codigo_limpio]=[precio, stock]
    return True

def eliminar_herramienta(codigo, herramientas, bodega):
    if buscar_producto(codigo, herramientas):
        clave_real=obtener_clave_real(codigo, herramientas)
        del herramientas[clave_real]
        del bodega [clave_real]
        return True
    return False

def mostrar_menu():
    print("===MENÚ PRINCIPAL===")
    print("1. Unidades por categoria.")
    print("2. Busqueda de herramientas por rango de precio.")
    print("3. Actualizar precio de herramienta.")
    print("4. Agregar herramienta.")
    print("5. ELiminar Herramienta.")
    print("6. Salir")

def leer_opcion():
    while True:
        try:
            op=int(input("Ingrese opción: "))
            if 1<=op<=6:
                return op
            print("Error: Debe seleccionar una opción válida.")
        except ValueError:
            print("Error. Debe ingresar una opción válida.")

def main():
    herramientas= {
        'H001':['Taladro Percutor', 'Electrica', 'Taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True],
    }

    bodega={
        'H001': [89990, 9],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }
    opcion=0
    while opcion!=6:
        mostrar_menu()
        opcion=leer_opcion()

        if opcion==1:
            cat=input("Ingrese Categoría: ")
            stock_por_categoria(cat, herramientas, bodega)

        elif opcion==2:
            while True:
                try:
                    min_p=int(input("Ingrese el precio mínimo: "))
                    max_p=int(input("Ingrese el precio máximo: "))
                    if min_p<0 or max_p>0 or min_p > max_p:
                        print(f"Las herramientas encontradas son {herramientas}")
                    else:
                        break
                except ValueError:
                    print("Debe ingresar los valores enteros.")
            busqueda_precio_rango(min_p, max_p, herramientas, bodega)

        elif opcion==3:
            cod=input("Ingrese el codigo de la herramienta: ")
            while True:
                precio_herramienta=input("Ingrese nuevo precio: ")
                if actualizar_stock(precio_herramienta):
                    nuevo_stock=int(precio_herramienta)
                    break
                print("Error: Ingrese stock válido.")
            if actualizar_stock(cod,nuevo_stock, bodega):
                print("Stock Actualizado.")
            else:
                print("El codigo no existe")

        elif opcion==4:
            codigo=input("ingrese codigo: ")
            nombre=input("Ingrese nombre: ")
            categoria=input("Ingrese categoría: ")
            subcategoria=input("Ingrese subcategoria: ")
            marca=input("Ingrese marca")
            pais_origen=input("Ingrese país de orígen: ")
            es_electrica=input("Ingrese S/N: ")
            precio=input("Ingrese el precio: ")
            unidades=input("Ingrese unidades: ")

            if not validar_texto(codigo):
                print("Error: No puede estar vacío")
            elif buscar_producto(codigo, herramientas):
                print("El codigo ya existe.")
            elif not validar_texto(nombre):
                print("No puede estar vacío.")
            elif not validar_texto(categoria):
                print("No puede estar vacía.")
            elif not validar_texto(subcategoria):
                print("No puede estar vacía.")
            elif not validar_texto(marca):
                print("No puede estar vacía.")
            elif not validar_texto(pais_origen):
                print("No puede estar vacía.")
            elif not validar_texto(es_electrica):
                print("No puede estar vacía.")
            elif not validar_precio(precio):
                print("Error: debe ingresar un número entero mayor a cero.")
            elif not validar_texto(unidades):
                print("Error: no puede estar vacío")

        elif opcion==5:
            cod=input("Ingrese el codigo del artículo que desea eliminar: ")
            if eliminar_herramienta(cod, herramientas, bodega):
                print("Producto eliminado exitosamente.")
            else:
                print("El código no existe.")

        elif opcion==6:
            print("Programa Finalizado.")
main()






