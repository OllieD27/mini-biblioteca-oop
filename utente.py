import random

class Utente:

    def __init__(self,utente,eta):
        self.utente = utente
        self.eta = abs(eta)

    @property
    def crea_id_utente(self):
        id_matricola = []
        for i in range(len(self.utente)):
            id_matricola.append(str(random.randint(0,10)))
        matricola = "".join(id_matricola)
        self.id_utente = matricola
        return matricola

    @property
    def info(self):
        return f"Nome: {self.utente} - Eta: {self.eta} - Matricola: {self.crea_id_utente}"


    def __str__(self):
        return f"{self.utente}"
