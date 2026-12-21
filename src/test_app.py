import unittest
from app import carregar, extrair_minutos, montar_plano

class Testes(unittest.TestCase):
    def test_tempo(self):
        for texto, esperado in [("tenho 40 minutos", 40), ("2 horas", 120), ("1h30", 90), ("1,5 hora", 90), ("oi", None)]:
            self.assertEqual(extrair_minutos(texto), esperado, texto)

    def test_plano(self):
        ids = lambda m, f: [t["id"] for t in montar_plano(carregar(), m, f)]
        self.assertEqual(ids(60, set()), ["1", "2"])
        self.assertEqual(ids(20, set()), [])
        self.assertEqual(ids(90, {"1", "2", "3"}), ["4", "5"])

if __name__ == "__main__":
    unittest.main()
