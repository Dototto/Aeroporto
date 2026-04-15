from it.corso.progetto.persona.CartaDImbarco import CartaDImbarco
from it.corso.progetto.persona.Persona import Persona


class Passeggero(Persona):
    def __init__(self, nome, eta, carta_di_imbarco : CartaDImbarco):
        super().__init__(nome, eta)
        self.set_carta_di_imbarco(carta_di_imbarco)

    def get_carta_di_imbarco(self):
        return self.__carta_di_imbarco
    def set_carta_di_imbarco(self, carta_di_imbarco):
        if isinstance(carta_di_imbarco, CartaDImbarco):
            self.__carta_di_imbarco = carta_di_imbarco
        else:
            raise ValueError('Carta di imbarco deve essere un oggetto')

    def __str__(self):
        return f'Nome: {super().getNome()}, Eta: {super().getEta()}, Carta di imbarco: {self.__carta_di_imbarco}'