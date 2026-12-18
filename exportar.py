"""Módulo de exportación de gastos a CSV y texto."""

import csv


def exportar_csv(gastos, ruta):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=["descripcion", "monto", "categoria"])
        escritor.writeheader()
        escritor.writerows(gastos)


def exportar_txt(gastos, ruta):
    with open(ruta, "w", encoding="utf-8") as archivo:
        for g in gastos:
            archivo.write(f"{g['descripcion']};{g['monto']};{g['categoria']}\n")
