from it.corso.progetto.persona.Persona import Persona


class Crew(Persona):

    MANSIONI_VALIDE = ["tecnico", "steward"]

    def __init__(self, nome, eta, mansione):
        super().__init__(nome, eta)
        self.set_mansione(mansione)

    def get_mansione(self):
        return self.__mansione

    def set_mansione(self, mansione):
        if not isinstance(mansione, str):
            raise TypeError("La mansione deve essere una stringa")

        mansione = mansione.lower()

        if mansione not in Crew.MANSIONI_VALIDE:
            raise ValueError("Mansione non valida. Deve essere 'tecnico' o 'steward'")

        self.__mansione = mansione

    def __str__(self):
        return f'Nome: {super().getNome()}, Eta: {super().getEta()}, Mansione: {self.__mansione}'
