import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reportes import total_general, total_por_categoria


class TestReportes(unittest.TestCase):
    def test_totales(self):
        datos = [
            {"descripcion": "Pan", "monto": 2.5, "categoria": "comida"},
            {"descripcion": "Taxi", "monto": 10, "categoria": "transporte"},
        ]
        self.assertEqual(total_general(datos), 12.5)
        self.assertEqual(total_por_categoria(datos)["comida"], 2.5)


if __name__ == "__main__":
    unittest.main()
