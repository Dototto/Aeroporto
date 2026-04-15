import io
import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO

from it.corso.progetto.aereo.Aereo import Aereo
from it.corso.progetto.persona.Capitano import Capitano
from it.corso.progetto.persona.CartaDImbarco import CartaDImbarco
from it.corso.progetto.persona.Crew import Crew
from it.corso.progetto.persona.Passeggero import Passeggero


class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.aereo = Aereo(500, "AZ123", 2)
        self.capitano = Capitano("Marco", 50, 1200)
        self.crew = Crew("Sara", 30, "steward")
        self.passeggero = Passeggero("Anna", 25, CartaDImbarco("AZ123"))
        self.passeggero_errato = Passeggero("Luca", 22, CartaDImbarco("FR999"))

    def test_costruttore(self):
        self.assertEqual(500, self.aereo.get_ore_di_volo())
        self.assertEqual("AZ123", self.aereo.get_codice_di_volo())
        self.assertEqual(2, self.aereo.get_capienza())

    def test_set_ore_di_volo_negativo(self):
        with self.assertRaises(ValueError):
            self.aereo.set_ore_di_volo(-1)

    def test_set_codice_di_volo_vuoto(self):
        with self.assertRaises(ValueError):
            self.aereo.set_codice_di_volo("")

    def test_set_capienza_negativa(self):
        with self.assertRaises(ValueError):
            self.aereo.set_capienza(-1)

    def test_aggiungi_capitano(self):
        risultato = self.aereo.aggiungi_capitano(self.capitano)
        self.assertTrue(risultato)

    def test_aggiungi_crew(self):
        risultato = self.aereo.aggiungi_crew(self.crew)
        self.assertTrue(risultato)

    def test_aggiungi_passeggero(self):
        risultato = self.aereo.aggiungi_passeggero(self.passeggero)
        self.assertTrue(risultato)

    def test_aggiungi_passeggero_volo_errato(self):
        risultato = self.aereo.aggiungi_passeggero(self.passeggero_errato)
        self.assertFalse(risultato)

    def test_controllo_capitano(self):
        self.aereo.aggiungi_capitano(self.capitano)
        self.assertTrue(self.aereo.controllo_capitano())

    def test_conta_passeggeri(self):
        self.aereo.aggiungi_passeggero(self.passeggero)
        self.assertEqual(1, self.aereo.conta_passeggeri())


if __name__ == '__main__':
    unittest.main()
