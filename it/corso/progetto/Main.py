from it.corso.progetto.aereo.Aereo import Aereo
from it.corso.progetto.persona.Capitano import Capitano
from it.corso.progetto.persona.CartaDImbarco import CartaDImbarco
from it.corso.progetto.persona.Crew import Crew
from it.corso.progetto.persona.Passeggero import Passeggero

import requests


def main():
    aereo = Aereo(500, "AZ123", 2)
    capitano = Capitano("Marco", 45, 800)
    capitano_non_valido = Capitano("Luca", 40, 200)
    crew = Crew("Sara", 30, "steward")
    passeggero1 = Passeggero("Anna", 25, CartaDImbarco("AZ123"))
    passeggero2 = Passeggero("Paolo", 32, CartaDImbarco("AZ123"))
    passeggero_volo_errato = Passeggero("Giulia", 29, CartaDImbarco("FR999"))
    aereo.aggiungi_capitano(capitano)
    aereo.aggiungi_capitano(capitano_non_valido)
    aereo.aggiungi_crew(crew)
    aereo.aggiungi_passeggero(passeggero1)
    aereo.aggiungi_passeggero(passeggero2)
    aereo.aggiungi_passeggero(passeggero_volo_errato)
    aereo.stampa_persone()

if __name__ == "__main__":
    main()