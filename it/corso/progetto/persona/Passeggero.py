from it.corso.progetto.persona.CartaDImbarco import CartaDImbarco
from it.corso.progetto.persona.Persona import Persona


class Passeggero(Persona):
    def __init__(self, nome, eta, carta_di_imbarco : CartaDImbarco):
        super().__init__(nome, eta)
        self.__carta_di_imbarco = carta_di_imbarco

    def get_carta_di_imbarco(self):
        return self.__carta_di_imbarco
    def set_carta_di_imbarco(self, carta_di_imbarco):
        self.__carta_di_imbarco = carta_di_imbarco

    def __str__(self):
        return f'Nome: {super().getNome()}, Eta: {super().getEta()}, Carta di imbarco: {self.__carta_di_imbarco}'