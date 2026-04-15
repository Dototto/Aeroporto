class CartaDImbarco:
    def __init__(self, codice_di_volo):
        self.__codice_di_volo = codice_di_volo

    def get_codice_di_volo(self):
        return self.__codice_di_volo
    def set_codice_di_volo(self, codice_di_volo):
        if codice_di_volo == "":
            raise ValueError('Codice di volo non valido')
        else:
            self.__codice_di_volo = codice_di_volo

    def __str__(self):
        return f'Codice Di Volo: {self.__codice_di_volo}'