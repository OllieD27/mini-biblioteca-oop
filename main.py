from libro import Libro
from utente import Utente
from prestito import Prestito
from biblioteca import Biblioteca

program_is_on = True

bib = Biblioteca("libri.json")

while program_is_on:
	print("Benvenuto nella biblioteca Digitale \n")
	bib.mostra_libri()
	nome = input("Inserisci nome: ")
	eta = int(input("Inserisci eta: "))
	if eta <= 15:
		print("Eta non consentita in biblioteca")
	else:
		utente = Utente(nome,eta)
		prestare = input("Vuoi presta un libro S/N : ").strip().lower()
		if prestare == "s":
			giorni = int(input("Scegli per quanti giorni: "))
			scegli_libro = input("Sceglio un titolo ")
			if bib.cerca_libro(scegli_libro):
				libro = Libro(bib.libro)
				if libro.copie >= 1:
					prestito = Prestito(utente,libro.titolo,giorni)
					bib.rimuovi_copia()
					bib.salvi_dati("libri.json")
			else:
				print("Libro non c'e nel database")