import json


class Biblioteca:
    def __init__(self,libri):
        with open(libri,"r") as x:
            self.catalogo = json.load(x)
        self.libro = None

    def mostra_libri(self):
        for libro in self.catalogo:
            print(f"Autore: {libro["autore"]} - Titolo: {libro["titolo"]} - Anno: {libro["anno"]} - Copie Disponibili: {libro["copie_disponibili"]} \n")
        return

    def cerca_libro(self,titolo):
        for libro in self.catalogo:
            if titolo.strip().casefold() == libro["titolo"].casefold():
                self.libro = libro
                return self.libro

    def rimuovi_copia(self):
        self.libro["copie_disponibili"] -=1
        return self.libro

    def salvi_dati(self,libri):
        with open(libri , "w") as file:
            json.dump(self.catalogo,file,indent=4)
        return self.catalogo