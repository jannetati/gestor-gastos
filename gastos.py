"""Módulo A: registrar y listar gastos."""


def agregar_gasto(gastos):
    descripcion = input("Descripción: ")
    monto = float(input("Monto (S/): "))
    categoria = input("Categoría (comida/transporte/otros): ")
    gastos.append({"descripcion": descripcion, "monto": monto, "categoria": categoria})
    print("Gasto agregado.")


def listar_gastos(gastos):
    if not gastos:
        print("No hay gastos registrados.")
        return
    for i, g in enumerate(gastos, start=1):
        print(f"{i}. {g['descripcion']} - S/ {g['monto']:.2f} ({g['categoria']})")


def buscar_gasto(gastos, texto):
    return [g for g in gastos if texto.lower() in g["descripcion"].lower()]
