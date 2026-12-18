import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gastos import buscar_gasto


class TestGastos(unittest.TestCase):
    def test_buscar_gasto(self):
        datos = [
            {"descripcion": "Pan", "monto": 2.5, "categoria": "comida"},
            {"descripcion": "Taxi", "monto": 10, "categoria": "transporte"},
        ]
        self.assertEqual(len(buscar_gasto(datos, "pan")), 1)


if __name__ == "__main__":
    unittest.main()
