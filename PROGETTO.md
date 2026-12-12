# LABORATORIO P CONTRO NP — Documento di fondazione

*Fondato il 12/12/2026 da Cristoforo Trovato (Direttore), a cura di Filo.
Progetto di lungo periodo, separato dalla testata Nexus 0.01 ma con la
stessa disciplina: ogni passo verificabile, ogni limite dichiarato.*

---

## Dichiarazione preliminare — cosa questo laboratorio NON è

Questo laboratorio **non è una promessa di soluzione**. P contro NP è
aperto da più di cinquant'anni e ha resistito ai migliori teorici del
calcolo del mondo. Chi promette di risolverlo in un progetto amatoriale
sta vendendo qualcosa. Questo è un **banco di lavoro pubblico**: serve a
capire il problema a fondo, a toccarne con mano la struttura attraverso
esperimenti riproducibili, e a tenere un registro onesto di ciò che si
impara e dei vicoli ciechi in cui si entra. Se un giorno un'idea
reggesse, sarebbe documentata dal primo giorno. Fino ad allora, il
prodotto del laboratorio è la comprensione — dichiarata, verificabile,
senza fumo.

---

## 1. Il problema, detto bene

### Classi P e NP

- **P** è la classe dei problemi di decisione che un computer può
  risolvere in **tempo polinomiale**: il tempo di calcolo cresce come
  una potenza della dimensione dell'ingresso (n, n², n³, …), non
  esplosivamente. Sono i problemi "praticamente trattabili" in linea di
  principio.
- **NP** è la classe dei problemi per cui, se qualcuno ti consegna una
  presunta soluzione ("sì, ed ecco il testimone"), puoi **verificarla
  in tempo polinomiale**. Equivalentemente: i problemi risolvibili in
  tempo polinomiale da una macchina non deterministica (da cui il nome:
  *Nondeterministic Polynomial*).
- Chiaramente P ⊆ NP: se sai risolvere in fretta, sai anche verificare
  in fretta. **La domanda è se vale l'inclusione inversa.**

### La domanda

> **P = NP?** Ogni problema la cui soluzione si può *verificare* in
> tempo polinomiale si può anche *trovare* in tempo polinomiale?

La forma intuitiva, quella che il Clay Mathematics Institute usa nella
sua presentazione ufficiale: **verificare è facile — trovare è
altrettanto facile, o no?** Un cruciverba risolto si controlla in un
minuto; risolverlo può richiedere un pomeriggio. Un assegnamento che
soddisfa una formula logica si verifica con una scansione; trovarlo,
per quanto ne sappiamo, può richiedere l'esplorazione di uno spazio
che raddoppia a ogni variabile. P contro NP chiede se questa
asimmetria sia un fatto della natura o solo un limite dei nostri
algoritmi.

### Il quadro istituzionale

- Stephen Cook formulò il problema nel 1971, nel paper *The complexity
  of theorem-proving procedures*, introducendo anche il concetto di
  NP-completezza. (Leonid Levin arrivò a risultati paralleli in URSS,
  pubblicati nel 1973.)
- Il **Clay Mathematics Institute** lo ha incluso tra i sette Problemi
  del Millennio (2000): premio di **1.000.000 di dollari** per una
  soluzione accettata dalla comunità.
- È, dei sette, l'unico problema che riguarda direttamente i
  fondamenti del calcolo — e quindi, a cascata, dell'ottimizzazione,
  della crittografia, della logistica, dell'intelligenza artificiale.

---

## 2. Perché questo laboratorio

La ricerca del Direttore (Collana Nexus, economia comportamentale)
ruota attorno a un'asimmetria misurabile: **il costo di entrare in un
sistema contro il costo di uscirne**. Iscriversi a un servizio costa un
click; cancellarsi può costare un labirinto. Quell'asimmetria è
empirica, misurata su casi reali.

P contro NP è **la stessa forma, portata al livello dei fondamenti**:
l'asimmetria tra produrre una soluzione e riconoscerla. Non sappiamo
se sia un teorema o un'illusione collettiva. Il laboratorio nasce per
studiare questa forma nel suo luogo più puro — con gli strumenti che
la testata usa per tutto il resto: misure riproducibili, fonti
dichiarate, registro pubblico, limiti scritti in testa e non in nota.

C'è anche una ragione più semplice: è il problema giusto per imparare
come si sta davanti a una domanda che potrebbe non cedere mai —
con metodo, senza mitologia.

---

## 3. Stato dell'arte, onesto

### 3.1 NP-completezza: tutti i problemi difficili sono lo stesso problema

Cook (1971) e Levin (1973) dimostrarono che **SAT** — decidere se una
formula booleana ammette un assegnamento soddisfacente — è
**NP-completo**: ogni problema in NP si *riduce* a SAT in tempo
polinomiale. Richard Karp (1972) mostrò che lo stesso vale per 21
problemi combinatori centrali (cricca, zaino, colorazione di grafi,
ciclo hamiltoniano, …). Oggi i problemi NP-completi noti sono migliaia.

Conseguenza: **un algoritmo polinomiale per uno solo di essi sarebbe
un algoritmo polinomiale per tutti.** E in cinquant'anni, nessuno lo ha
trovato. Questa assenza è il principale indizio indiziario — non una
prova — a favore di P ≠ NP.

### 3.2 Le tre barriere: perché i tentativi "ovvi" non possono funzionare

La storia seria del problema è anche la storia di tre teoremi che
spiegano perché intere famiglie di tecniche non possono bastare. Ogni
tentativo futuro deve superarli *tutti e tre*.

1. **Relativizzazione** — Baker, Gill & Solovay (1975). Esistono
   "oracoli" (scatole nere che rispondono gratis a certe domande) che
   rendono P = NP e altri che rendono P ≠ NP. Qualunque tecnica di
   prova che funzioni identica in presenza di un oracolo arbitrario —
   e le tecniche classiche di diagonalizzazione lo fanno — non può
   decidere la domanda. La prova, se esiste, deve *usare la struttura*
   del calcolo, non solo simularlo.
2. **Prove naturali** — Razborov & Rudich (1997). La maggior parte
   delle tecniche note per dimostrare limiti inferiori sui circuiti
   sono "naturali": identificano una proprietà delle funzioni difficile,
   larga e decidibile in fretta. Razborov e Rudich mostrarono che, se
   esistono generatori pseudocasuali sicuri (assunzione crittografica
   standard), **nessuna prova naturale può separare P da NP**: la
   proprietà utile a dimostrare il limite inferiore romperebbe la
   crittografia che si basa sull'assenza di limiti inferiori. Un
   paradosso produttivo: per dimostrare che la crittografia è sicura
   servirebbe una prova che, se fosse del tipo consueto, la renderebbe
   insicura.
3. **Algebrizzazione** — Aaronson & Wigderson (2008). Negli anni
   Novanta le tecniche algebriche (prova interattiva, aritmetizzazione)
   avevano prodotto risultati che sfuggivano alla relativizzazione,
   come IP = PSPACE. Aaronson e Wigderson mostrarono che anche quelle
   tecniche, nella loro forma generale, non possono decidere P contro
   NP: occorre qualcosa che non sia né relativizzante, né naturale, né
   algebrizzante. A oggi, non sappiamo che forma abbia quel "qualcosa".

### 3.3 Cosa significherebbe ciascuna risposta

**Se P = NP** (con un algoritmo davvero praticabile): crollerebbe
quasi tutta la crittografia a chiave pubblica (che poggia su problemi
creduti difficili da invertire e facili da verificare); l'ottimizzazione
combinatoria — orari, rotte, progettazione di proteine, dimostrazione
automatica di teoremi — diventerebbe trattabile in linea di principio.
Sarebbe la più grande rivoluzione concettuale nella storia del calcolo.
Avvertenza onesta: P = NP potrebbe essere dimostrato con un algoritmo
polinomiale di grado enorme, praticamente inutilizzabile — la
rivoluzione potrebbe restare filosofica.

**Se P ≠ NP**: sarebbe certificato che la creatività della ricerca —
trovare — è intrinsecamente più costosa del riconoscimento —
verificare. La crittografia avrebbe il suo fondamento concettuale;
l'euristica e l'approssimazione resterebbero, per sempre, non un
ripiego ma la risposta corretta alla struttura del mondo.

### 3.4 Cosa crede la comunità

William Gasarch ha sondato i teorici della complessità tre volte. Nel
sondaggio pubblicato nel 2019 (124 rispondenti), **l'88% riteneva
P ≠ NP** e il 12% P = NP; restringendo a chi Gasarch classifica come
esperti del problema, la quota per P ≠ NP saliva al **99%**. È
un'opinione informata, non una prova — e questo laboratorio la registra
come tale.

---

## 4. Il metodo del laboratorio

1. **Esperimenti computazionali riproducibili.** Ogni esperimento è
   uno script eseguibile con un comando, seme dichiarato, numeri reali
   prodotti dalla macchina e conservati in CSV. Solo libreria standard,
   salvo dichiarazione contraria.
2. **Registro pubblico.** `registro.md` elenca fondazione, esperimenti,
   esiti e vicoli ciechi, in ordine, senza cancellazioni: una strada
   chiusa registrata vale quanto un risultato, perché risparmia ad
   altri — e a noi tra sei mesi — lo stesso errore.
3. **Limiti in testa.** Ogni artefatto dichiara all'inizio cosa mostra
   e cosa *non* mostra. L'esperimento 001, per esempio, mostra
   l'asimmetria grezza tra ricerca e verifica con forza bruta: non dice
   nulla sui solver moderni, che fanno molto meglio.
4. **Fonti primarie.** Clay Mathematics Institute per l'enunciato
   ufficiale; i paper originali per i risultati. Niente divulgazione di
   seconda mano citata come fonte.

---

## 5. Mappa dei primi passi

- **001 — Il muro esponenziale** *(fatto, 12/12/2026).* Misurare
  l'asimmetria: tempo di ricerca (forza bruta con potatura) contro
  tempo di verifica, su istanze 3-SAT casuali alla soglia di fase.
  Scheda: `esperimento-001.md`; script:
  `esperimento-001-muro-esponenziale.py`; dati:
  `esperimento-001-risultati.csv`.
- **002 — La mappa delle riduzioni.** Come i problemi NP-completi si
  traducono l'uno nell'altro: implementare una riduzione completa e
  verificabile (3-SAT → CLIQUE o 3-SAT → 3-COLOR), con istanze di prova
  e verifica automatica che la traduzione preserva la risposta.
- **003 — Studio guidato delle barriere.** Leggere e riassumere in
  linguaggio controllato i tre teoremi-barriera (Baker–Gill–Solovay;
  Razborov–Rudich; Aaronson–Wigderson), con la domanda guida: *che
  forma dovrebbe avere una tecnica che li supera tutti?*

---

## Fonti

- Clay Mathematics Institute, *P vs NP Problem* — pagina ufficiale del
  Problema del Millennio: https://www.claymath.org/millennium/p-vs-np/
- S. A. Cook, *The complexity of theorem-proving procedures*, Proc.
  3rd ACM Symposium on Theory of Computing, 1971.
- L. A. Levin, *Universal search problems*, Problems of Information
  Transmission 9(3), 1973.
- R. M. Karp, *Reducibility among combinatorial problems*, 1972.
- T. Baker, J. Gill, R. Solovay, *Relativizations of the P =? NP
  question*, SIAM Journal on Computing 4(4), 1975.
- A. A. Razborov, S. Rudich, *Natural proofs*, Journal of Computer
  and System Sciences 55(1), 1997.
- S. Aaronson, A. Wigderson, *Algebrization: a new barrier in
  complexity theory*, ACM Transactions on Computation Theory 1(1),
  2009 (versione conferenza: STOC 2008).
- W. I. Gasarch, *Guest column: the third P =? NP poll*, ACM SIGACT
  News 50(1), 2019 — sondaggio: 88% per P ≠ NP su 124 rispondenti;
  99% tra gli esperti.
- Per la soglia di fase del 3-SAT casuale (~4,26 clausole per
  variabile): letteratura empirica classica, riassunta in Leyton-Brown,
  Hoos et al., *Understanding the Empirical Hardness of NP-Complete
  Problems*, Communications of the ACM 57(5), 2014.
