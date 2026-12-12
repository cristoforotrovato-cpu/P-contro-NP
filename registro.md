# REGISTRO DEL LABORATORIO P CONTRO NP

*Registro pubblico del laboratorio: fondazione, esperimenti, esiti,
vicoli ciechi. Le voci si aggiungono in ordine e non si cancellano.*

---

## Voce 001 — 12/12/2026 · Fondazione ed Esperimento 001

**Fondazione.** Il Direttore (Cristoforo Trovato) istituisce il
Laboratorio P contro NP come progetto di lungo periodo, separato dalla
testata Nexus 0.01, con la stessa disciplina: ogni passo verificabile,
ogni limite dichiarato, nessuna promessa di dimostrazione. Documento di
fondazione: `PROGETTO.md` — il problema detto bene (P, NP, Clay
Institute, premio 1.000.000 $), lo stato dell'arte con le tre barriere
(relativizzazione 1975; prove naturali 1997; algebrizzazione 2008), il
metodo e la mappa dei primi tre passi.

**Esperimento 001 — Il muro esponenziale: ESEGUITO.**
Ipotesi: su 3-SAT casuale alla soglia di fase (~4,26 clausole per
variabile), il tempo di ricerca a forza bruta cresce esponenzialmente
mentre quello di verifica resta lineare, e il loro rapporto esplode.
Metodo: backtracking con potatura banale (dichiarato: non un solver
intelligente), seme 20261212, 7 istanze per n, mediane, n da 10 a 28.
Esito: **ipotesi confermata sulla scala misurabile** — nodi di ricerca
mediani da 36 (n = 10) a 14.504 (n = 28); tempo di verifica da 6,3 a
17,4 microsecondi (lineare); rapporto ricerca/verifica da 67 a 29.538.
Limite dichiarato: istanze minuscole, muro solo intuito; i solver
moderni fanno ordini di grandezza meglio — l'esperimento mostra
l'asimmetria grezza, non lo stato dell'arte. Scheda completa:
`esperimento-001.md`; dati: `esperimento-001-risultati.csv`.

**Prossimo passo dichiarato — 002: la mappa delle riduzioni.**
Implementare una riduzione completa e verificabile tra problemi
NP-completi (3-SAT → CLIQUE o 3-SAT → 3-COLOR), con verifica automatica
che la traduzione preserva la risposta su istanze di prova.
