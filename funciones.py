from datetime import datetime
import random

costo = 0
diccionario_datos = {}
ultimo_numero_serie = 0
bingo_nombre = ""
hora = 0
fecha_separada = ""
num_series = []
num_serie_almacen = []

def menu():

    global hora
    global fecha_separada
    global costo
    global bingo_nombre

    print()
    print("REGISTRO DE BINGOS")
    if costo > 0:
        print(bingo_nombre)
        print(f"{' '.join(fecha_separada):<20} {hora:<8} Costo S./ {costo:<10}")
    print("-------------------------")
    print("1. Configurar informacion")
    print("2. Comprar BINGOS")
    print("3. Visualizar compras")
    print("4. Juego del BINGO")
    print("5. Typear 'salir' ")
    print()

def configurar_informacion(opcion):
    
    global hora
    global fecha_separada
    global costo
    global bingo_nombre

    costo_anterior = 0
    
    nuevo_costo = input("Costo S/: ")
    while True:
        if nuevo_costo.isdigit() and int(nuevo_costo) > 0:
            costo_anterior = costo
            costo = int(nuevo_costo)
            print(f"Costo actualizado de {costo_anterior} a: S/ {costo}")
            break
        else:
            nuevo_costo = input("Por favor, ingrese un monto valido. ")
    
    meses_del_año = {
    1: "Enero",
    2: "Febrero",
    3: "Marzo",
    4: "Abril",
    5: "Mayo",
    6: "Junio",
    7: "Julio",
    8: "Agosto",
    9: "Septiembre",
    10: "Octubre",
    11: "Noviembre",
    12: "Diciembre"
    }
    
    fecha_hora = datetime.now()
    hora = fecha_hora.strftime("%H:%M")
    fecha = fecha_hora.strftime("%d/%m/%Y")
    bingo_nombre = input("Ingrese el nombre del BINGO --> ")
    
    fecha_separada = fecha.split("/")
    for clave, valor in meses_del_año.items():
        if clave == int(fecha_separada[1]):
            fecha_separada[1] = valor
            break

    print("Informacion para la compra")
    print("----------------------------")
    print()
    print(f"Informacion: {bingo_nombre}")
    print(f"Fecha: {" ".join(fecha_separada)}")
    print(f"Hora: {hora}")
    print(f"Costo S/. {costo}")


def comprar_bingos(opcion):
    
    global diccionario_datos, ultimo_numero_serie, num_series
    
    print("COMPRANDO BINGOS", "\n")
    
    # Validacion de nombre
    nombre = input("Nombre: ")
    while True:
        count_nombre = 0
        nombre_lista = list(nombre)
        for i in range(len(nombre_lista)):
            if nombre_lista[i].isalpha() or nombre_lista[i].isspace():
                count_nombre += 1
        if count_nombre == len(nombre_lista):
            break
        else:
            nombre = input("Ingrese un nombre valido: ")
               
    # Validacion de DNI
    dni = input("DNI: ")
    while True:
        if len(dni) != 8 or not dni.isdigit():
            dni = input("Escriba un DNI válido (8 dígitos): ")
        else:
            dni = int(dni)
            break
        
    # Validacion de correo
    email = input("Email: ")
    while True:
        if "@" in email and (email.endswith("gmail.com") or email.endswith("hotmail.com")
                             or email.endswith( "outlook.com")) and "." in email:
            break  # Sale del bucle si el email es válido
        else:
            email = input("Escriba un email válido: ")
    
    # Validacion de cantidad
    cantidad = input("Cantidad de Bingos: ")
    while True:
        if cantidad.isalpha() or int(cantidad) <= 0:
            cantidad = input("Escriba solo numeros o numeros mayores a 0: ")
        else:
            cantidad = int(cantidad)
            break

    # Costo total
    costo_total = costo * cantidad
    print(f"Costo total: S/ {costo_total}")
    
    validacion = input("(A)ceptar o (C)ancelar: ")
    
    while True:
        
        if validacion.upper() == "A":
            
            print()
            print("Compra realizada correctamente")
            print(f"Comprador: {nombre} {dni} {email}")
            print(f"Cantidad de bingos: {cantidad}  Total: S/ {costo_total}")
            print("Los bingos generados son: ")
            print()
            
            # Fecha y hora
            fecha_hora_compra = datetime.now()
            hora_compra = fecha_hora_compra.strftime("%H:%M")
            fecha_compra = fecha_hora_compra.strftime("%d/%m/%Y")
            
            # Generamos el numero de serie
            num_series = []
            bingos_dic = []
            
            for _ in range(cantidad):
                ultimo_numero_serie += 1  # Incrementamos el último número de serie
                numero_serie = str(ultimo_numero_serie).zfill(3)  # Formateamos a 3 dígitos
                num_series.append(numero_serie)
                num_serie_almacen.append(numero_serie)

                # Generamos los bingos    
                bingo = [[0 for _ in range(5)] for _ in range(6)]
                palabra_bingo = list("BINGO")
                
                x = 1
                y = 15
                
                for i in range(5):
                    bingo[0][i] = palabra_bingo[i]
                for i in range(len(bingo[0])):
                    numeros_usados = set()
                    for j in range(1, len(bingo)):
                        while True:
                            num = random.randint(x, y)
                            if num not in numeros_usados:
                                bingo[j][i] = num
                                numeros_usados.add(num)
                                break
                    x += 15
                    y += 15
                    
                bingo[(len(bingo) + 1) // 2][len(bingo[0]) // 2] = "*"
                bingos_dic.append(bingo)
                
                print("Numero de serie: ", numero_serie)
                for fila in bingo:
                    print(" ".join(f"{str(num):>2}" for num in fila))
                print()
                
            compra_id = len(diccionario_datos) + 1
            diccionario_datos[compra_id] = {
                    "nombre": nombre,
                    "fecha": fecha_compra,
                    "hora": hora_compra,
                    "bingos": bingos_dic,
                    "cantidad": cantidad,
                    "num_series": str(num_series[0]) + "-" + str(num_series[-1]),
                    "total": costo_total
                }
            break
        
        elif validacion.upper() != "C" or validacion.upper() != "A":
            validacion = input("(A)ceptar o (C)ancelar: ")
        else:
            break

def visualizar_compras():
    
    global diccionario_datos
    
    print()
    print("VISUALIZANDO COMPRAS")
    print()
    
    if not diccionario_datos:
        print("No hay compras registradas.")
    else:
        # Encabezados alineados con el numero de compra incluido
        print(f"{' '} {'Nombre':<20} {'FechaHora':<20} {'Cant':<5} {'Num. Serie':<10} {'Total(S/)':<10}")
        
        # Imprimir cada compra alineada
        for compra_id, info in diccionario_datos.items():
            fecha_hora = f"{info['fecha']} {info['hora']}"
            print(f"{compra_id} {info['nombre']:<20} {fecha_hora:<20} {info['cantidad']:<5} {info['num_series']:<10} {info['total']:<10}")
            
        #Total a pagar
        total = sum(info['total'] for info in diccionario_datos.values())
        print(f"\n{'Total':<60} {total:<10}")
        

def ver_bingos():
    
    global diccionario_datos, num_serie_almacen
    
    print()
    ver_bingos = input("1. Ver bingos (si/no): ").lower()
    
    while True:
        if ver_bingos == "si":
            print()
            codigo = input("Ingrese el su id de compra para visualizar sus bingos: ")
            while True:
                if codigo.isalpha() or len(codigo) > 1 or len(codigo) < 1:
                    codigo = input("Por favor, ingrese un codigo valido: ")
                else:
                    codigo = int(codigo)
                    break
            print()
            
            for compra_id, info in diccionario_datos.items():
                if compra_id == codigo:
                    indice = 0
                    for id_compra, info_compra in diccionario_datos.items():
                        if id_compra < compra_id:
                            indice += len(info_compra['bingos'])
                    for bingo in info['bingos']:
                        print("Numero de serie: ", num_serie_almacen[indice])
                        for fila in bingo:
                            print(" ".join(f"{str(num):>2}" for num in fila))
                        print()
                        indice += 1
            break
        elif ver_bingos == "no":
            break
        else:
            ver_bingos = input("Por favor, ingrese una respuesta valida (si/no): ").lower()

def juego_del_bingo():
    
    global diccionario_datos, num_serie_almacen
    
    print()
    print("Juego del BINGO")
    print()
    
    jugadores = input("Ingrese su id de compra para poder jugar: ")
    
    while True:
        if jugadores.isalpha():
            jugadores = input("Ingrese su id de compra para poder jugar: ")
        else:
            jugadores = int(jugadores)
            break
        
    juego_bingo = [[ "__" for _ in range(16)] for _ in range(5)]  #Creamos el grafico del bingo donde se va a jugar
    
    for i in range(len("BINGO")):
        juego_bingo[i][0] = "BINGO"[i]
    for fila in juego_bingo:
        print(" ".join(f"{str(num):>2}" for num in fila))

    print()

    while True:
        
        comando_aleatorio = input("Aprete (S) para generar un número aleatorio o (N) para salir del programa: ").upper()
        
        if comando_aleatorio != 'S' and comando_aleatorio != "N":
            comando_aleatorio = input("Aprete S para generar un número aleatorio: ").upper()
        if comando_aleatorio == "N":
            break
        if comando_aleatorio == "S":
            numero_aleatorio = random.randint(1, 75)
            numeros_usados2 = set()
            if numero_aleatorio not in numeros_usados2:
                numeros_usados2.add(numero_aleatorio)
                print(f"Número aleatorio generado: {numero_aleatorio}")
                if 1 <= numero_aleatorio <= 15:
                    juego_bingo[0][numero_aleatorio] = numero_aleatorio
                elif 16 <= numero_aleatorio <= 30:
                    juego_bingo[1][numero_aleatorio - 15] = numero_aleatorio
                elif 31 <= numero_aleatorio <= 45:
                    juego_bingo[2][numero_aleatorio - 30] = numero_aleatorio
                elif 46 <= numero_aleatorio <= 60:
                    juego_bingo[3][numero_aleatorio - 45] = numero_aleatorio
                elif 61 <= numero_aleatorio <= 75:
                    juego_bingo[4][numero_aleatorio - 60] = numero_aleatorio

                for fila in juego_bingo:
                    print(" ".join(f"{str(num):>2}" for num in fila))
                print()
                
                print("Los 5 bingos con mas numeros marcados actualmente: ", "\n")
                
                # Imprimir los bingos del usuario
                for compra_id, info in diccionario_datos.items():
                    if compra_id == jugadores:
                        indice = 0
                        for id_compra, info_compra in diccionario_datos.items():
                            if id_compra < compra_id:
                                indice += len(info_compra['bingos'])
                                
                        #Recorremos las matrices para poner "*"
                        bingos_con_mas_numeros_marcados = []
                        for x in info['bingos']:
                            for i in range(len(x)):
                                for j in range(len(x[0])):
                                    if x[i][j] == numero_aleatorio:
                                        x[i][j] = str(x[i][j]) + "*"
                                        
                            # Agregar contador de números marcados
                            count_marcados = sum(1 for fila in x for num in fila if isinstance(num, str) and num.endswith("*"))
                            bingos_con_mas_numeros_marcados.append((count_marcados, x, num_serie_almacen[indice]))
                            indice += 1
                            
                        # Ordenar los bingos según el número de asteriscos
                        bingos_con_mas_numeros_marcados.sort(key=lambda x: x[0], reverse=True)
                        
                        #Imprime los 5 bingos con mas asteriscos
                        for i, (count_marcados, bingo, num_serie) in enumerate(bingos_con_mas_numeros_marcados[:5]):
                            print(f"Número de serie: {num_serie} --> Numeros marcados: {count_marcados - 1}")
                            for fila in bingo:
                                print(" ".join(f"{str(num):>2}" for num in fila))
                            print()
                            
            guardar_resultados(bingos_con_mas_numeros_marcados)
                            
            juego_terminado = False
            num_ganador = ""
            
            for i, (count_marcados, bingo, num_serie) in enumerate(bingos_con_mas_numeros_marcados[:5]):
                if bingos_con_mas_numeros_marcados[i][0] == 24:
                    juego_terminado = True
                    num_ganador = num_serie
                    break
        
        #Se termina el juego e imprime el ganador
        if juego_terminado == True:
            print(f"Felicidades BINGO!!! {num_ganador} fue el bingo ganador!")
            print("Bingo ganador:")
            for fila in bingos_con_mas_numeros_marcados[0][1]:
                print(" ".join(f"{str(num):>2}" for num in fila))
            break


def guardar_resultados(bingos_con_mas_numeros_marcados):
    
    with open("resultados_bingo.txt", "w") as archivo:
        archivo.write("Constancia del bingo jugado \n")
        print()
        archivo.write("Bingo ganador:\n")
        for fila in bingos_con_mas_numeros_marcados[0][1]:
            archivo.write(" ".join(f"{str(num):>2}" for num in fila))
            archivo.write("\n")

        archivo.write("\n\nMejores 5 bingos:\n")
        for i, (count_marcados, bingo, num_serie) in enumerate(bingos_con_mas_numeros_marcados[:5]):
            archivo.write(f"\n{i+1}. Bingo: {num_serie} --> Numeros marcados: {count_marcados - 1}\n")
            for fila in bingo:
                archivo.write(" ".join(f"{str(num):>2}" for num in fila))
                archivo.write("\n")
