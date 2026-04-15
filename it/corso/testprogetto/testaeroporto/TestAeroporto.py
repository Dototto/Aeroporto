import unittest

from it.corso.progetto.aereo.Aereo import Aereo
from it.corso.progetto.aeroporto.Aeroporto import Aeroporto


class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.aeroporto = Aeroporto("Fiumicino", 2)
        self.aereo1 = Aereo(300, "AZ100", 150)
        self.aereo2 = Aereo(400, "FR200", 180)
        self.aereo3 = Aereo(500, "LH300", 200)

    def test_getter_setter(self):
        self.assertEqual("Fiumicino", self.aeroporto.get_nome())
        self.assertEqual(2, self.aeroporto.get_capienza())
        self.assertEqual([], self.aeroporto.get_aerei())

        self.aeroporto.set_nome("Malpensa")
        self.aeroporto.set_capienza(3)
        self.aeroporto.set_aerei([self.aereo1])

        self.assertEqual("Malpensa", self.aeroporto.get_nome())
        self.assertEqual(3, self.aeroporto.get_capienza())
        self.assertEqual([self.aereo1], self.aeroporto.get_aerei())

    def test_str(self):
        self.assertEqual("Nome: Fiumicino, Capienza: 2", str(self.aeroporto))

    def test_aggiungi_aereo_valido(self):
        risultato = self.aeroporto.aggiungi_aereo(self.aereo1)

        self.assertTrue(risultato)
        self.assertIn(self.aereo1, self.aeroporto.get_aerei())

    def test_aggiungi_aereo_tipo_errato(self):
        risultato = self.aeroporto.aggiungi_aereo("aereo")

        self.assertFalse(risultato)
        self.assertEqual([], self.aeroporto.get_aerei())

    def test_aggiungi_aereo_oltre_capienza(self):
        self.aeroporto.aggiungi_aereo(self.aereo1)
        self.aeroporto.aggiungi_aereo(self.aereo2)

        risultato = self.aeroporto.aggiungi_aereo(self.aereo3)

        self.assertFalse(risultato)
        self.assertNotIn(self.aereo3, self.aeroporto.get_aerei())

    def test_conta_aerei(self):
        self.aeroporto.aggiungi_aereo(self.aereo1)
        self.aeroporto.aggiungi_aereo(self.aereo2)

        self.assertEqual(2, self.aeroporto.conta_aerei())

    def test_rimuovi_aereo_presente(self):
        self.aeroporto.aggiungi_aereo(self.aereo1)

        risultato = self.aeroporto.rimuovi_aereo(self.aereo1)

        self.assertEqual(self.aereo1, risultato)
        self.assertNotIn(self.aereo1, self.aeroporto.get_aerei())

    def test_rimuovi_aereo_assente(self):
        risultato = self.aeroporto.rimuovi_aereo(self.aereo1)
        self.assertIsNone(risultato)

    def test_rimuovi_aereo_casuale_lista_vuota(self):
        risultato = self.aeroporto.rimuovi_aereo_casuale()
        self.assertIsNone(risultato)

    def test_rimuovi_aereo_casuale_lista_non_vuota(self):
        self.aeroporto.aggiungi_aereo(self.aereo1)
        self.aeroporto.aggiungi_aereo(self.aereo2)

        risultato = self.aeroporto.rimuovi_aereo_casuale()

        self.assertIn(risultato, [self.aereo1, self.aereo2])
        self.assertEqual(1, len(self.aeroporto.get_aerei()))


if __name__ == '__main__':
    unittest.main()
