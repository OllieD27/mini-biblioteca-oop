
Il progetto ha molto da migliorare nella funzionalita callback ecc.
E scalabile con margini di miglioramento in ogni modulo, pero come Progetto 1 e gia oltre a quanto richiesto.

Il progetto l'ho provato a dividere in diversi moduli per separare ogni compito e per non avere tutto in un unico modulo.

La classe Biblioteca e quella che legge titoli dei libri da un JSON e ritorna il titolo scelto.
Ha come compiti ti leggere il file, mostrare i libri disponibili, cercare il titolo in base all'input, rimuovere
una copia di quel libro e salvare di nuovo il catalogo in modo che dopo ogni iterazione il catalogo mostrato e aggiornato

La classe Libro prende quel titolo scelto e ritorna una vesione pulita.

Lo stesso vale per la classe Utente, dove prende Nome e Eta da un input e crea l'oggetto. Dentro c'e anche una
funzionalita che crea una matricola per ogni oggetto prendendo come riferimento il len() del Nome e ritorna una serie di
numeri a caso in base a quell len().

Il Main e l'orchestratore dove prende gli input necessari e crea gli oggetti in base ad ogni input preso.

Dove si puo migliorare:

1. Tutto - e un progetto comunque fatto per mostrare il livello quanto appreso fino in questa parte del corso.
2. Biblioteca - Al momento non necessita di grandi miglioramenti se non documentare i metodi.
3. Utente - Si potrebbe aggiungere un metodo per salvare i dati dell'utente Nome, Eta, Matricola.
4. Prestito - Come nell' Utente necessita di un metodo di salvare i dati. Chi ha preso cosa.
5. Main - Mancano di condizioni di uscita. Fallback in caso di input errati. Commenti senz'altro. Forse altre condizioni
    in caso di un progetto scalabile.

Il progetto per quello che erano le consegne:

                1.Parte 1 - Variabili e tipi di dati
                2.Parte 2 - Strutture Dati
                3.Parte 3 - Classi e OOP
                4.Parte 4 - Funzionalita

Credo di averle fatte tutte.