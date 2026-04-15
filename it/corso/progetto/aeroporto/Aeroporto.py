from random import choice

from it.corso.progetto.aereo.Aereo import Aereo


class Aeroporto:
    def __init__(self, nome, capienza):
        self.set_nome(nome)
        self.set_capienza(capienza)
        self.__aerei = []

    def get_nome(self):
        return self.__nome
    def get_capienza(self):
        return self.__capienza
    def get_aerei(self):
        return self.__aerei

    def set_nome(self, nome):
        if nome == "":
            raise ValueError("il nome non deve essere vuoto")
        else:
            self.__nome = nome

    def set_capienza(self, capienza):
        if capienza < 0:
            raise ValueError("la capienza non deve essere negativa")
        else:
            self.__capienza = capienza
    def set_aerei(self, aerei):
        self.__aerei = aerei

    def __str__(self):
        return f'Nome: {self.__nome}, Capienza: {self.__capienza}'

    def aggiungi_aereo(self, aereo):
        if not isinstance(aereo, Aereo):
            return False
        if self.conta_aerei() < self.__capienza:
            self.__aerei.append(aereo)
            return True
        return False

    def rimuovi_aereo_casuale(self):
        if not self.__aerei:  # lista vuota
            return None

        aereo = choice(self.__aerei)
        self.__aerei.remove(aereo)
        return aereo

    def rimuovi_aereo(self, aereo):
        if aereo in self.__aerei:
            self.__aerei.remove(aereo)
            return aereo
        return None

    def conta_aerei(self):
        conta = 0
        for aereo in self.__aerei:
            if isinstance(aereo, Aereo):
                conta += 1
        return conta
