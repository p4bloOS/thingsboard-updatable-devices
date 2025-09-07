# TO-DO
# Este script debe sacar un paquete actualización parcial a partir de 2 completos
import os
import sys

def main(file1, file2):
    # Verificar si los archivos existen
    if not os.path.isfile(file1):
        print(f"Error: El archivo '{file1}' no existe.")
        sys.exit(1)

    if not os.path.isfile(file2):
        print(f"Error: El archivo '{file2}' no existe.")
        sys.exit(1)

    print(f"Ambos archivos existen:\n1. {file1}\n2. {file2}")

if __name__ == "__main__":
    # Verificar que se han pasado exactamente 2 argumentos
    if len(sys.argv) != 3:
        print("Uso: python script.py <ruta_al_archivo1> <ruta_al_archivo2>")
        sys.exit(1)

    # Obtener las rutas de los archivos desde los argumentos
    archivo1 = sys.argv[1]
    archivo2 = sys.argv[2]

    # Llamar a la función principal
    main(archivo1, archivo2)
