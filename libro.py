import json


class Libro:
    def __init__(self,libro):
        self.libro = libro
        self.titolo = libro["titolo"]
        self.autore = libro["autore"]
        self.anno = libro["anno"]
        self.copie = libro["copie_disponibili"]


    def __str__(self):
        return f"{self.titolo} - {self.autore} - {self.anno} - {self.copie}"

    @property
    def info(self):
        return f"Autore: {self.autore} - Titolo: {self.titolo} - Anno: {self.anno} - Copie Disponibili: {self.copie}"

