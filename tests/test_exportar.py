import csv
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from exportar import exportar_csv


class TestExportar(unittest.TestCase):
    def test_exportar_csv(self):
        datos = [{"descripcion": "Pan", "monto": 2.5, "categoria": "comida"}]
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "salida.csv")
            exportar_csv(datos, ruta)
            with open(ruta, encoding="utf-8") as f:
                filas = list(csv.DictReader(f))
        self.assertEqual(filas[0]["descripcion"], "Pan")


if __name__ == "__main__":
    unittest.main()
