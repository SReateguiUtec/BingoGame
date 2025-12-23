from funciones import menu, configurar_informacion, comprar_bingos, visualizar_compras, ver_bingos, juego_del_bingo

def main():
    
    while True:
        # Mostrar menú y pedir opción al usuario
        menu()
        opcion = input("Elige una opción: ")
        
        #Validar la opcion del usuario
        while True:
            if opcion.isdigit() and 1 <= int(opcion) <= 4:
                opcion = int(opcion)
                break
            elif opcion == "salir":
                break
            else:
                opcion = input("Por favor, ingrese una opción válida (1, 2, 3, 4 o salir) -> ")
            
        if opcion == 1:
            print()
            configurar_informacion(opcion)
        elif opcion == 2:
            print()
            comprar_bingos(opcion)
        elif opcion == 3:
            print()
            visualizar_compras()
            ver_bingos()
        elif opcion == 4:
            print()
            juego_del_bingo()
        elif opcion == "salir":
            break
            
        # Preguntar si el usuario quiere volver al menú
        print()
        
        continuar = input("0. ¿Desea volver al menu principal? (si/no): ").lower()
        while True:
            if continuar != "si" and continuar != "no":
                continuar = input("Por favor, ingrese 'si' o 'no': ").lower()
            else:
                break
            
        if continuar == "no":
            print("!Gracias por usar el programa, te esperamos de nuevo!")
            break


if __name__ == "__main__":
    main()
