# PERCORSI SPARK 001 — Cinque deviazioni di lavoro per il Laboratorio P contro NP

*A cura di Spark, il Generatore di deviazioni, 12/12/2026. Materia prima:
la mappa degli approcci di Scout (voce 002) e il documento di fondazione
del laboratorio.*

**Dichiarazione obbligatoria, in testa e non in nota.** Nessuno dei
cinque percorsi che seguono è una via alla dimostrazione di P contro NP,
né una scorciatoia, né un candidato serio a diventarlo. Sono ipotesi di
lavoro per un laboratorio piccolo: modi per stare vicini al problema con
le mani, imparare dove le tecniche si rompono, e accumulare artefatti
verificabili invece di opinioni. Il mio rendimento atteso è scritto nel
mio statuto: nove idee su dieci non servono a niente. Qui ce ne sono
cinque; fate voi la statistica. Ogni percorso dichiara, per ciascuna
delle tre barriere (relativizzazione — Baker–Gill–Solovay 1975; prove
naturali — Razborov–Rudich 1997; algebrizzazione — Aaronson–Wigderson
2008), se la evita, la aggira o ci sbatte. Dove non lo so, lo dico.

---

## Percorso 1 — IL BANCO DELLE PORTE

*Misurare su piccola scala, con numeri veri, il divario tra ACC0 e TC0:
la palestra empirica verso l'unico salto che la Famiglia 2 dichiara
aperto.*

**L'INCROCIO.** Famiglia 2 (complessità dei circuiti, metodo
algoritmico) × l'angolo del banco empirico riproducibile del TERRENO
LIBERO di Scout: nessuno, nelle fonti lette, mantiene un registro
pubblico di misure piccole e dichiarate pensato come allenamento verso
il salto ACC0 → TC0. L'incrocio non produce teoria: produce *intuizione
misurata* — quanto costa MAJORITY con porte di maggioranza (TC0) contro
quanto costa con porte AND/OR/MOD (ACC0), n per n, finché i numeri sono
esatti.

**IL PRIMO PASSO CONCRETO.** Uno script (libreria standard) che:
(a) per n ≤ 4 calcola la dimensione *esatta* minima dei circuiti per
MAJORITY_n e PARITY_n con due insiemi di porte — {AND, OR, NOT, MOD2}
e {AND, OR, NOT, MAJ} — tramite ricerca esaustiva/DP sull'insieme delle
funzioni; (b) per n = 5…9 registra la dimensione delle migliori
costruzioni esplicite che sappiamo scrivere nei due modelli; (c)
emette una tabella CSV: n, funzione, porte, minimo esatto o miglior
costruzione, e il divario tra i due modelli. Un pomeriggio di lavoro,
un comando per riprodurlo.

**RISPETTO ALLE BARRIERE.**
- *Relativizzazione:* la aggira in forma — i circuiti sono non uniformi
  e gli oracoli non entrano in questo discorso; ma il banco non prova
  nulla, quindi non c'è nulla da relativizzare.
- *Prove naturali:* ci sbatte solo se qualcuno, guardando la tabella,
  proponesse una "proprietà larga e facile" delle funzioni difficili:
  il percorso lo vieta per statuto interno — si registrano misure, non
  proprietà.
- *Algebrizzazione:* non la tocca e non sa come la toccherebbe.

**PERCHÉ POTREBBE NON SERVIRE A NIENTE.** Perché a n ≤ 9 il divario
ACC0/TC0 potrebbe essere invisibile o fuorviante: le asintotiche non
abitano nei giocattoli, e il salto vero potrebbe dipendere da fenomeni
che compaiono solo molto più in alto. Rischio concreto: una bellissima
tabella che insegna solo come si fanno le tabelle.

---

## Percorso 2 — MCSP IN LOGICA

*Chiedere alla logica di Fagin di descrivere un problema che parla di
circuiti: meta-complessità detta nella lingua della complessità
descrittiva.*

**L'INCROCIO.** Famiglia 7 (meta-complessità: MCSP, K^t) × Famiglia 5
(complessità descrittiva): è l'angolo 1 del TERRENO LIBERO di Scout —
le caratterizzazioni logiche sono state applicate alle classi classiche,
quasi mai ai problemi meta. Se MCSP avesse una forma logica
sorprendentemente semplice, la sua NP-durezza forse si potrebbe
guardare con strumenti nuovi; se non ce l'ha, imparare *perché* è già
un dato.

**IL PRIMO PASSO CONCRETO.** Un esercizio in due tempi. (a)
Ri-derivazione guidata: scrivere, seguendo lo schema della prova di
Fagin (NP = logica esistenziale del second'ordine), la formula SO∃ che
esprime "la tabella di verità T è calcolata da un circuito di
dimensione ≤ s", sulle strutture che codificano le tabelle. (b)
Verifica meccanica a n = 2: un piccolo model checker (libreria
standard) valuta la formula su tutte le 16 funzioni di due variabili e
confronta l'esito con l'MCSP esatto calcolato per ricerca esaustiva:
le due colonne devono coincidere, riga per riga. La scheda si chiude
con il paragrafo onesto: MCSP sta in NP rispetto alla dimensione della
tabella, quindi la caratterizzazione SO∃ *banale* esiste già per Fagin —
il contenuto non banale sarebbe solo una caratterizzazione in un
frammento più debole, e il percorso dichiara di non averla.

**RISPETTO ALLE BARRIERE.**
- *Relativizzazione:* non lo so — le caratterizzazioni logiche non
  relativizzano in modo ovvio, ma nessuno in questo percorso sta
  separando classi: si sta descrivendo un problema.
- *Prove naturali:* la cammina a fianco, e va detto: Kabanets–Cai
  (2000) legano MCSP proprio alle prove naturali — se MCSP fosse
  facile, le prove naturali esisterebbero e la crittografia cadrebbe.
  Il percorso usa la barriera come bussola, non la supera.
- *Algebrizzazione:* non la tocca.

**PERCHÉ POTREBBE NON SERVIRE A NIENTE.** Perché il rischio è
dimostrare con grande cura una cosa che Fagin rende automatica dal
1974, e scoprire che la versione interessante (frammenti deboli,
località) richiede teoria dei modelli finiti vera, non un fine
settimana. Probabile esito: un esercizio ben fatto e una porta chiusa
con eleganza.

---

## Percorso 3 — L'EVITAMENTO ALLA SBARRA

*Portare il range avoidance davanti a un giudice che non ha mai
interrogato: i sistemi di dimostrazione proposizionale.*

**L'INCROCIO.** Famiglia 7 (range avoidance: Chen–Hirahara–Ren; Li;
Korten–Pitassi) × Famiglia 3 (complessità delle dimostrazioni): è
l'angolo 2 del TERRENO LIBERO. Avoid è un problema di ricerca totale
studiato quasi solo in chiave circuiti; ma "il circuito C non è
suriettivo" è anche una tautologia proposizionale, e la sua *prova*
ha una lunghezza misurabile. Il ponte Pich–Santhanam (2026) tra limiti
sulle prove e limiti sui circuiti rende l'incrocio meno arbitrario di
quanto sembri.

**IL PRIMO PASSO CONCRETO.** Un esperimento piccolo e dichiarato: per
qualche circuito giocattolo C : {0,1}² → {0,1}³ e {0,1}³ → {0,1}⁴
(scritti a mano, di forme diverse), costruire la codifica
proposizionale di "C è suriettivo" — insoddisfacibile per conteggio —
e misurare con un piccolo risolutore DPLL scritto per l'occasione la
lunghezza della confutazione in risoluzione (nodi dell'albero,
conflitti). Controllo obbligatorio, nello stesso formato: istanze del
principio della piccionaia di dimensione confrontabile. Tabella CSV +
scheda: i principi di evitamento si comportano come la piccionaia o
meglio di lei?

**RISPETTO ALLE BARRIERE.**
- *Relativizzazione:* la aggira in forma — la lunghezza delle prove
  proposizionali riguarda sistemi specifici, non macchine con oracoli.
- *Prove naturali:* non ci sbatte direttamente (la barriera è sui
  circuiti, non sui sistemi di prova), ma il percorso eredita
  l'avvertenza: un limite inferiore qui varrebbe per la risoluzione,
  non per Frege — il gradino che conta resta lontanissimo.
- *Algebrizzazione:* non la tocca e non lo nasconde.

**PERCHÉ POTREBBE NON SERVIRE A NIENTE.** Perché con ogni probabilità
le istanze giocattolo si comporteranno esattamente come la piccionaia
di Haken (1985) ci ha già insegnato, e il laboratorio avrà rimisurato
un teorema noto con strumenti peggiori. Il valore residuo sarebbe solo
didattico — che non è zero, ma va chiamato col suo nome.

---

## Percorso 4 — IL PREZZO DELL'OSTACCO

*I coefficienti di Kronecker, cuore computazionale della GCT,
interrogati come oggetti di meta-complessità: quanto costa decidere
se un'ostruzione esiste?*

**L'INCROCIO.** Famiglia 4 (teoria della complessità geometrica) ×
Famiglia 7 (meta-complessità): è l'angolo 3 del TERRENO LIBERO. Le
ostruzioni di molteplicità — l'unica via GCT rimasta dopo che le
ostruzioni di occorrenza sono state escluse (Ikenmeyer–Panova 2016;
Bürgisser–Ikenmeyer–Panova 2019) — vivono o muoiono sui coefficienti
di Kronecker, la cui difficoltà computazionale è studiata dai due lati
separatamente e quasi mai insieme.

**IL PRIMO PASSO CONCRETO.** Uno script che calcola i coefficienti di
Kronecker *esatti* per tutte le terne di partizioni di n, per n = 3…7,
dalla tabella dei caratteri del gruppo simmetrico S_n costruita con la
regola di Murnaghan–Nakayama (aritmetica esatta, libreria standard):
g(λ,μ,ν) = (1/n!) Σ_σ χλ(σ) χμ(σ) χν(σ). Verifica su valori piccoli
pubblicati, tabella dei tempi al crescere di n, e registro del punto
in cui il giocattolo muore. Nessuna geometria, nessuna pretesa: solo
il costo di produzione delle ostruzioni, misurato dove è misurabile.

**RISPETTO ALLE BARRIERE.**
- *Relativizzazione:* la GCT dichiara di aggirarla usando la struttura
  algebrica; questo banco non può verificare la dichiarazione — la
  registra come dichiarazione.
- *Prove naturali:* plausibilmente la aggira — le ostruzioni non sono
  proprietà "larghe e facili" nel senso di Razborov–Rudich — ma
  "plausibilmente" è la parola onesta, e a scala di banco resta una
  parola.
- *Algebrizzazione:* la GCT sostiene di non algebrizzare nel senso di
  Aaronson–Wigderson pur usando l'algebra in modo massiccio; il
  percorso non ha strumenti per giudicare e lo ammette.

**PERCHÉ POTREBBE NON SERVIRE A NIENTE.** Perché i coefficienti a
n ≤ 7 sono filatelia: le ostruzioni di molteplicità, se mai
funzioneranno, vivranno a scale che nessun banco raggiunge, e la
teoria delle rappresentazioni necessaria anche solo per *leggere* i
risultati veri si mangerebbe il laboratorio per mesi prima del primo
artefatto. È il percorso con la matematica più bella e la probabilità
di resa pratica più bassa dei cinque.

---

## Percorso 5 — IL PROGRAMMA PIÙ CORTO

*La complessità di Kolmogorov limitata nel tempo, resa giocattolo
dichiarato: diagonalizzazione e meta-complessità nella stessa stanza.*

**L'INCROCIO.** Famiglia 1 (diagonalizzazione) × Famiglia 7
(meta-complessità, K^t): il punto esatto in cui le due famiglie si
toccano nella letteratura vera — Liu & Pass (FOCS 2020) caratterizzano
le funzioni unidirezionali tramite la difficoltà in media di K^t.
L'incrocio del laboratorio è in miniatura: costruire una macchina
universale giocattolo e *guardare* la K^t comportarsi, invece di
leggerne soltanto.

**IL PRIMO PASSO CONCRETO.** Definire una minuscola macchina a
registri (istruzioni dichiarate in scheda, una pagina) e un programma
interprete; enumerare i programmi per lunghezza crescente,
eseguendoli con un limite di tempo dichiarato; tabulare, per ogni
stringa binaria fino a lunghezza ~10–12, la K^t giocattolo (il
programma più corto che la produce entro il limite). Output: la
tabella completa in CSV e una scheda con le due osservazioni attese —
quasi tutte le stringhe risultano incomprimibili già nel giocattolo
(conteggio), e la tabella dipende dalla macchina scelta (il teorema di
invarianza, a questa scala, è una promessa non mantenuta: va scritto).

**RISPETTO ALLE BARRIERE.**
- *Relativizzazione:* la famiglia di K^t è famosa perché i suoi
  argomenti *non* relativizzano in modo standard — è parte della sua
  promessa; il giocattolo, sia chiaro, non verifica nessuna promessa:
  misura lunghezze di programmi.
- *Prove naturali:* ci cammina sopra consapevolmente — la connessione
  Kabanets–Cai tra MCSP e prove naturali è la ragione per cui questi
  oggetti interessano; il percorso la usa come mappa, non la scavalca.
- *Algebrizzazione:* non la tocca.

**PERCHÉ POTREBBE NON SERVIRE A NIENTE.** Perché la K^t di una
macchina a registri inventata da noi non è la K^t della letteratura:
cambiano le costanti, cambiano i dettagli, e a lunghezza 12 non si
impara nulla che Shannon non sapesse nel 1949. L'esercizio rischia di
essere un presepe: tutto al suo posto, niente di vivo.

---

## La scommessa di Spark

**Consiglio al Direttore, come prossimo esercizio del laboratorio: il
Percorso 1, IL BANCO DELLE PORTE.** È l'unico dei cinque interamente
alla nostra scala: un pomeriggio, numeri esatti, un artefatto che resta
— e allena esattamente l'intuizione (circuiti, porte, non uniformità)
che serve a leggere tutto il resto della mappa, incluso il metodo
algoritmico di Williams. È anche il percorso che Scout, da solo, ha
giudicato l'unico alla portata delle forze attuali del laboratorio:
quando il generatore di deviazioni e l'inviato convergono, di solito
è perché la cosa è semplicemente vera.

**Butterei il Percorso 4, IL PREZZO DELL'OSTACCO** — come esercizio,
non come idea: va nel registro delle letture future, non nel piano di
lavoro. La sua matematica è la più bella dei cinque e la sua resa, per
un laboratorio di queste dimensioni, la più vicina a zero: è il
candidato perfetto a diventare il nostro vicolo cieco più costoso. Se
tra un anno avremo muscoli di teoria delle rappresentazioni, lo
riapriremo con altri occhi. Fino ad allora: scaffale alto, etichetta
onesta.

*Fine dei percorsi 001. Come da statuto: Spark propone, Check verifica,
il Direttore giudica. Nessuno di questi cinque salta la fila.*
