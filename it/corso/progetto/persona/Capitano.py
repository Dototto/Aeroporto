from it.corso.progetto.persona.Persona import Persona


class Capitano(Persona):
    def __init__(self, nome, eta, ore_di_volo):
        super().__init__(nome, eta)
        self.__ore_di_volo = ore_di_volo

    def get_ore_di_volo(self):
        return self.__ore_di_volo
    def set_ore_di_volo(self, ore_di_volo):
        if ore_di_volo < 0:
            raise ValueError('Ore di volo non possono essere negative')
        else:
            self.__ore_di_volo = ore_di_volo


    def __str__(self):
        return f'Nome: {super().getNome()}, Eta: {super().getEta()}, Ore di volo: {self.__ore_di_volo}'