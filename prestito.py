
class Prestito:

    def __init__(self,utente, libro,giorni):
        self.utente = utente
        self.libro = libro
        self.giorni = giorni


    def dettagli_info(self):
        return f"Utente: {self.utente} - Titolo: {self.libro} - Giorni in prestito: {self.giorni}"
