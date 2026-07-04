import random
import sys

# Diccionario en memoria para simular la base de datos de los tickets
tickets_db = {}

def limpiar_pantalla():
    print("\n" + "="*50 + "\n")

def menu_alta_ticket():
    while True:
        limpiar_pantalla()
        print("====== Ingrese los datos para Generar un nuevo Ticket ======")
        nombre = input("Ingrese su Nombre: ").strip()
        sector = input("Ingrese su Sector: ").strip()
        asunto = input("Ingrese Asunto: ").strip()
        problema = input("Ingrese un Mensaje: ").strip()
        
        if not nombre or not sector or not asunto or not problema:
            print("\n[Error] Todos los campos son obligatorios.")
            input("Presione Enter para intentar de nuevo...")
            continue
        
        # Generar número aleatorio único entre 1000 y 9999
        while True:
            num_ticket = str(random.randint(1000, 9999))
            if num_ticket not in tickets_db:
                break
        
        # Guardar ticket
        tickets_db[num_ticket] = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "problema": problema
        }
        
        # Diseño exacto de la captura de pantalla
        print("\n" + "="*50)
        print("          Se genero el siguiente Ticket")
        print("="*50)
        print(f"Su nombre: {nombre:<20} N°Ticket: {num_ticket}")
        print(f"Sector: {sector}")
        print(f"Asunto: {asunto}")
        print(f"\nMensaje: {problema}")
        print("="*50)
        print("          Recordar su numero de Ticket")
        print("="*50)
        
        opcion = input("\nDesea generar un nuevo Ticket? (s/n): ").strip().lower()
        if opcion != 's':
            break

def menu_leer_ticket():
    while True:
        limpiar_pantalla()
        print("====== Leer un Ticket Almacenado ======")
        num_ticket = input("Ingrese el numero de ticket: ").strip()
        
        if num_ticket in tickets_db:
            t = tickets_db[num_ticket]
            print("\n" + "-"*50)
            print(f"          Ticket N° {num_ticket} encontrado")
            print("-"*50)
            print(f"Nombre: {t['nombre']}")
            print(f"Sector: {t['sector']}")
            print(f"Asunto: {t['asunto']}")
            print(f"Mensaje: {t['problema']}")
            print("-"*50)
        else:
            print(f"\n[Error] No se encontró ningún ticket con el número {num_ticket}.")
        
        opcion = input("\nDesea leer otro ticket? (s/n): ").strip().lower()
        if opcion != 's':
            break

def main():
    while True:
        limpiar_pantalla()
        print("----------------------------------------")
        print("  Hola bienvenido al sistema de Ticktes")
        print("----------------------------------------")
        print("1 - Generar un Nuevo Ticket")
        print("2 - Leer un Ticket")
        print("3 - Salir")
        print("----------------------------------------")
        opcion = input("Seleccione: ").strip()
        
        if opcion == '1':
            menu_alta_ticket()
        elif opcion == '2':
            menu_leer_ticket()
        elif opcion == '3':
            confirmar = input("\n¿Está seguro que desea salir? (s/n): ").strip().lower()
            if confirmar == 's':
                print("\n¡Gracias por usar el sistema! Saliendo...")
                sys.exit()
        else:
            print("\n[Opción Incorrecta] Intente de nuevo.")
            input("Presione Enter para continuar...")

if __name__ == '__main__':
    main()