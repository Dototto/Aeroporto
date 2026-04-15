import unittest

from it.corso.progetto.persona.Capitano import Capitano
from it.corso.progetto.persona.CartaDImbarco import CartaDImbarco
from it.corso.progetto.persona.Crew import Crew
from it.corso.progetto.persona.Passeggero import Passeggero
from it.corso.progetto.persona.Persona import Persona


class MyTestCase(unittest.TestCase):
    def test_persona_getter_setter(self):
        persona = Persona("Mario", 30)

        self.assertEqual("Mario", persona.getNome())
        self.assertEqual(30, persona.getEta())

        persona.setNome("Luigi")
        persona.setEta(35)

        self.assertEqual("Luigi", persona.getNome())
        self.assertEqual(35, persona.getEta())

    def test_persona_str(self):
        persona = Persona("Mario", 30)
        self.assertEqual("Nome: Mario, Eta: 30", str(persona))

    def test_carta_imbarco_getter_setter(self):
        carta = CartaDImbarco("AZ123")

        self.assertEqual("AZ123", carta.get_codice_di_volo())

        carta.set_codice_di_volo("FR999")
        self.assertEqual("FR999", carta.get_codice_di_volo())

    def test_carta_imbarco_str(self):
        carta = CartaDImbarco("AZ123")
        self.assertEqual("Codice Di Volo: AZ123", str(carta))

    def test_passeggero_getter_setter(self):
        carta = CartaDImbarco("AZ123")
        passeggero = Passeggero("Anna", 25, carta)

        self.assertEqual(carta, passeggero.get_carta_di_imbarco())

        nuova_carta = CartaDImbarco("FR222")
        passeggero.set_carta_di_imbarco(nuova_carta)

        self.assertEqual(nuova_carta, passeggero.get_carta_di_imbarco())

    def test_passeggero_str(self):
        carta = CartaDImbarco("AZ123")
        passeggero = Passeggero("Anna", 25, carta)
        self.assertEqual(f"Nome: Anna, Eta: 25, Carta di imbarco: {carta}", str(passeggero))

    def test_capitano_getter_setter(self):
        capitano = Capitano("Carlo", 50, 1200)

        self.assertEqual(1200, capitano.get_ore_di_volo())

        capitano.set_ore_di_volo(1500)
        self.assertEqual(1500, capitano.get_ore_di_volo())

    def test_capitano_str(self):
        capitano = Capitano("Carlo", 50, 1200)
        self.assertEqual("Nome: Carlo, Eta: 50, Ore di volo: 1200", str(capitano))

    def test_crew_set_mansione_valida(self):
        crew = Crew("Luca", 28, "tecnico")
        self.assertEqual("tecnico", crew.get_mansione())

    def test_crew_accetta_maiuscole_minuscole(self):
        crew = Crew("Sara", 26, "Steward")
        self.assertEqual("steward", crew.get_mansione())

    def test_crew_mansione_non_stringa(self):
        with self.assertRaises(TypeError):
            Crew("Luca", 28, 123)

    def test_crew_mansione_non_valida(self):
        with self.assertRaises(ValueError):
            Crew("Luca", 28, "pilota")


if __name__ == '__main__':
    unittest.main()
