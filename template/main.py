from utils.menus import mostrar_menu_principal
while True:
    opcion = mostrar_menu_principal()
    if opcion == "1":
        print("Mostrando productos...")
    elif opcion == "2":
        print("Saliendo...")
        break
    else:
        print("Opción inválida")