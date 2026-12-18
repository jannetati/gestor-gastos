# Gestor de Gastos

Aplicación en Python para registrar, listar, resumir y exportar gastos desde la consola. Versión de referencia integrada a partir de las plantillas de la práctica, publicada con asistencia de ChatGPT. El historial de esta publicación no representa aportes individuales de los estudiantes.

## Organización de módulos

| Rol de la práctica | Módulo | Función |
|---|---|---|
| A | `gastos.py` | Registro, listado y búsqueda de gastos |
| B | `reportes.py` | Totales y gasto mayor |
| C | `exportar.py` | Exportación a CSV y texto |

## Cómo ejecutar

Requiere Python 3.10 o superior. No necesita dependencias externas.

```bash
git clone https://github.com/jannetati/gestor-gastos.git
cd gestor-gastos
python main.py
```

## Opciones del menú

- [x] Agregar gasto
- [x] Listar gastos
- [x] Ver reportes
- [x] Exportar a CSV

La aplicación guarda los datos en memoria durante la sesión y crea `reporte.csv` al elegir la opción 4.

## Pruebas

```bash
python -m unittest discover -s tests -v
```

Consulta la [documentación de Git](https://git-scm.com/doc) para practicar ramas y colaboración.
