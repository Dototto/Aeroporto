class Persona:
    def __init__(self, nome, eta):
        self.setNome(nome)
        self.setEta(eta)

    def getNome(self):
        return self.__nome
    def getEta(self):
        return self.__eta
    def setNome(self, nome):
        if nome == "":
            raise ValueError("Nome cannot be empty")
        else:
            self.__nome = nome
    def setEta(self, eta):
        if eta <= 0:
            raise ValueError("L'eta deve essere >= 0")
        else:
            self.__eta = eta

    def __str__(self):
        return f'Nome: {self.__nome}, Eta: {self.__eta}'