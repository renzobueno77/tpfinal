import random
import string
import sys

def limpiar_pantalla():
    print("\n" + "="*50 + "\n")

def generar_password(tipo, largo=12):
    if tipo == '1':
        caracteres = string.ascii_letters
    elif tipo == '2':
        caracteres = string.digits
    elif tipo == '3':
        caracteres = string.ascii_letters + string.digits
    elif tipo == '4':
        caracteres = string.ascii_letters + string.digits + string.punctuation
    else:
        return None
    return "".join(random.choice(caracteres) for _ in range(largo))

def main():
    while True:
        limpiar_pantalla()
        print("-----------* WELCOME *-----------")
        print("  Generador de Contraseñas V0.1")
        print("-------*»-----------(•‿•)-----------«*-------")
        print("\nSeleccione una de las siguientes opciones:")
        print("  » 1. Generar contraseña solo de Letras.")
        print("  » 2. Generar contraseña solo de números.")
        print("  » 3. Generar contraseña Letras y Números.")
        print("  » 4. Generar contraseña Letras , Números y Caracteres.")
        print("  » 0. Salir.")
        
        opcion = input("\n► Escriba la opcion seleccionada: ").strip()
        
        if opcion == '0':
            print("\n¡Programa finalizado!")
            sys.exit()
            
        if opcion in ['1', '2', '3', '4']:
            try:
                largo_in = input("Largo de contraseña (Enter para 12 por defecto): ").strip()
                largo = int(largo_in) if largo_in else 12
            except ValueError:
                largo = 12
                
            pwd = generar_password(opcion, largo)
            print("\n" + "-"*40)
            print(f" Su contraseña generada es:\n ► {pwd}")
            print("-"*40)
            input("\nPresione Enter para volver al menú...")
        else:
            print("\n[Opción Inválida]")
            input("Presione Enter para continuar...")

if __name__ == '__main__':
    main()