"""Módulo B: reportes de gastos."""


def total_general(gastos):
    return sum(g["monto"] for g in gastos)


def total_por_categoria(gastos):
    resultado = {}
    for g in gastos:
        resultado[g["categoria"]] = resultado.get(g["categoria"], 0) + g["monto"]
    return resultado


def gasto_mayor(gastos):
    return max(gastos, key=lambda g: g["monto"]) if gastos else None
