"""Gestor de Gastos - Proyecto de evaluación de Git."""

# === IMPORTS (cada integrante agrega su import debajo de esta línea) ===
from gastos import agregar_gasto, listar_gastos
from reportes import total_general, total_por_categoria
from exportar import exportar_csv

gastos = []


def mostrar_menu():
    print("\n=== GESTOR DE GASTOS ===")
    # === OPCIONES (cada integrante agrega su opción debajo de esta línea) ===
    print("1. Agregar gasto")
    print("2. Listar gastos")
    print("3. Ver reportes")
    print("4. Exportar a CSV")
    print("0. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")
        if opcion == "0":
            print("¡Hasta luego!")
            break
        # === ACCIONES (cada integrante agrega su bloque elif debajo de esta línea) ===
        elif opcion == "1":
            agregar_gasto(gastos)
        elif opcion == "2":
            listar_gastos(gastos)
        elif opcion == "3":
            print(f"Total general: S/ {total_general(gastos):.2f}")
            for cat, monto in total_por_categoria(gastos).items():
                print(f" - {cat}: S/ {monto:.2f}")
        elif opcion == "4":
            exportar_csv(gastos, "reporte.csv")
            print("Archivo reporte.csv creado")
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()
