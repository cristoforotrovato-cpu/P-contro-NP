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

---

## Voce 002 — 12/12/2026 · La mappa degli approcci

**Nota di priorità, registrata onestamente.** La voce 002 era stata
annunciata (voce 001) come "mappa delle riduzioni". Il Direttore ha
riordinato le priorità: prima la ricognizione del terreno, poi gli
esperimenti. Quindi: **002 = mappa degli approcci**; la mappa delle
riduzioni slitta a **003**.

**Mappa degli approcci: CONSEGNATA.** Scout ha mappato cinquant'anni
di attacchi a P contro NP da fonti primarie e autorevoli (Clay
Institute, arXiv, atti STOC/FOCS/CCC, survey Arora–Barak e Fortnow,
sondaggio Gasarch). Otto famiglie, ciascuna con idea di fondo,
risultati veri ottenuti, barriera che l'ha fermata e stato attuale:
(1) diagonalizzazione e relativizzazione; (2) complessità dei
circuiti — monotoni, AC0, metodo algoritmico di Williams; (3)
complessità delle dimostrazioni; (4) teoria della complessità
geometrica di Mulmuley–Sohoni; (5) complessità descrittiva e logica;
(6) approcci algebrici e algebrizzazione; (7) meta-complessità,
crittografia e range avoidance; (8) tentativi annunciati e falliti
(Deolalikar 2010; Blum 2017). Il documento chiude con una tabella
cronologica 1971 → 2025 e una sezione "Terreno libero" — lettura
dichiarata, non censimento — con gli incroci meno esplorati, materia
prima per Spark. Scheda completa: `mappa-approcci.md`.

**Risultato recente più rilevante verificato.** La linea
meta-complessità / range avoidance: Liu–Pass (FOCS 2020) —
funzioni unidirezionali ⟺ K^t difficile in media; Chen–Hirahara–Ren
e Li (2023–24) — S₂E richiede circuiti di dimensione quasi massima,
via algoritmi per il range avoidance. È il fronte più attivo degli
ultimi sei anni.

**Prossimo passo dichiarato — 003: la mappa delle riduzioni**
(ex 002): implementare una riduzione completa e verificabile tra
problemi NP-completi (3-SAT → CLIQUE o 3-SAT → 3-COLOR), con verifica
automatica che la traduzione preserva la risposta su istanze di
prova. In parallelo, Spark riceve la sezione "Terreno libero" della
mappa per generare percorsi alternativi.
