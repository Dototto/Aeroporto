from it.corso.progetto.persona.Capitano import Capitano
from it.corso.progetto.persona.Crew import Crew
from it.corso.progetto.persona.Passeggero import Passeggero


class Aereo:
    def __init__(self, ore_di_volo, codice_di_volo, capienza):
        self.set_ore_di_volo(ore_di_volo)
        self.set_codice_di_volo(codice_di_volo)
        self.set_capienza(capienza)
        self.__persone = []

    def get_ore_di_volo(self):
        return self.__ore_di_volo
    def get_codice_di_volo(self):
        return self.__codice_di_volo
    def get_capienza(self):
        return self.__capienza
    def get_persone(self):
        return self.__persone

    def set_ore_di_volo(self, ore_di_volo):
        if ore_di_volo < 0:
            raise ValueError('Ore di volo devono essere maggiori o uguali a 0')
        else:
            self.__ore_di_volo = ore_di_volo
    def set_codice_di_volo(self, codice_di_volo):
        if codice_di_volo == "":
            raise ValueError('Codice di volo non deve essere vuoto')
        else:
            self.__codice_di_volo = codice_di_volo
    def set_capienza(self, capienza):
        if capienza < 0:
            raise ValueError('Capienza non deve essere negativa')
        else:
            self.__capienza = capienza
    def set_persone(self, persone):
        self.__persone = persone

    def __str__(self):
        return f'Codice di volo: {self.__codice_di_volo}, Ore di volo: {self.__ore_di_volo}, Capienza: {self.__capienza}, Persone: {self.__persone}'

    def stampa_persone(self):
        if self.controllo_capitano() == False:
            print("Capitano non presente")
        else:
            for persona in self.__persone:
                if isinstance(persona, Capitano):
                    print(persona)
        print("############################")
        if self.controllo_crew() == False:
            print("Crew non presente")
        else:
            for persona in self.__persone:
                if isinstance(persona, Crew):
                    print(persona)
        print("############################")
        if self.conta_passeggeri() == 0:
            print("Passeggeri non presenti")
        else:
            for persona in self.__persone:
                if isinstance(persona, Passeggero):
                    print(persona)

    def aggiungi_capitano(self, capitano):
        if not isinstance(capitano, Capitano):
            return False
        if self.controllo_capitano() == False and capitano.get_ore_di_volo() >= self.__ore_di_volo:
            self.__persone.append(capitano)
            return True
        return False

    def rimuovi_capitano(self, capitano):
        if self.controllo_capitano() and capitano in self.__persone:
            self.__persone.remove(capitano)
            return True

        return False

    def aggiungi_passeggero(self, passeggero):
        if not isinstance(passeggero, Passeggero):
            return False
        if self.conta_passeggeri() < self.__capienza and passeggero.get_carta_di_imbarco().get_codice_di_volo() == self.__codice_di_volo:
            self.__persone.append(passeggero)
            return True
        return False


    def aggiungi_crew(self, crew):
        if not isinstance(crew, Crew):
            return False
        self.__persone.append(crew)
        return True

    def controllo_capitano(self):
        for persona in self.__persone:
            if isinstance(persona, Capitano):
                return True
        return False

    def conta_passeggeri(self):
        conta = 0
        for persona in self.__persone:
            if isinstance(persona, Passeggero):
                conta += 1
        return conta

    def controllo_crew(self):
        for persona in self.__persone:
            if isinstance(persona, Crew):
                return True
        return False
