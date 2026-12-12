# MAPPA DEGLI APPROCCI — Cinquant'anni di attacchi a P contro NP

*Voce 002 del Laboratorio P contro NP, a cura di Scout (l'Inviato),
12/12/2026. Fonti primarie e autorevoli: Clay Mathematics Institute,
arXiv, atti STOC/FOCS/CCC, survey riconosciute (Arora–Barak; Fortnow,
"The status of the P versus NP problem", 2009; sondaggio di Gasarch,
2019). Ogni risultato è citato con anno e riferimento. Ciò che non è
stato verificato è dichiarato tale o omesso. Limite in testa: questa è
una mappa di lettura, non un censimento completo della letteratura.*

---

## Famiglia 1 — Diagonalizzazione e relativizzazione

**IDEA DI FONDO.** La tecnica classica della teoria della calcolabilità:
costruire una macchina che "sconfigge" una per una tutte le macchine
polinomiali, enumerandole e facendo il contrario di ciò che fanno.
Funziona per le gerarchie di tempo e spazio; l'idea era applicarla a P
contro NP.

**RISULTATI VERI OTTENUTI.** Le gerarchie funzionano dove le classi
differiscono per risorse misurabili: teorema di gerarchia temporale
(Hartmanis–Stearns, 1965), gerarchia non deterministica (Cook, 1973;
Seiferas–Fischer–Meyer; Žák, 1983). La diagonalizzazione dà separazioni
vere tra classi esponenziali e resta un ingrediente dentro quasi ogni
altra famiglia (Williams la usa, in forma raffinata, nel 2011).

**DOVE SI È ROTTA.** Baker, Gill & Solovay (1975): esistono oracoli A e B
tali che P^A = NP^A e P^B ≠ NP^B. Ogni tecnica che "relativizza" —
cioè funziona identica qualunque sia l'oracolo — non può decidere la
domanda. La diagonalizzazione standard relativizza: è fuori gioco come
tecnica autonoma.

**STATO ATTUALE.** Trasformata: non più una strada, ma un *ingrediente*
e un *test di ammissione*. Ogni nuovo approccio deve dichiarare perché
non relativizza.

---

## Famiglia 2 — Complessità dei circuiti

**IDEA DI FONDO.** Dimenticare gli algoritmi e guardare l'hardware:
un circuito booleano di dimensione polinomiale per SAT dimostrerebbe
NP ⊆ P/poly (e, per Karp–Lipton, farebbe collassare la gerarchia
polinomiale). Provare che SAT richiede circuiti super-polinomiali
separerebbe le classi. È la strada dei *limiti inferiori*.

**RISULTATI VERI OTTENUTI.**
- Circuiti monotoni (senza NOT): Razborov (1985) dimostra che CLIQUE
  richiede circuiti monotoni di dimensione esponenziale; Alon–Boppana
  (1987) rafforzano. È il limite inferiore "grande" più classico.
- AC0 (profondità costante, AND/OR illimitati): PARITY non è in AC0 —
  Furst–Saxe–Sipser (1981) e Ajtai (1983); il lemma di commutazione di
  Håstad (1986) dà limiti esponenziali puliti.
- ACC0 (AC0 + porte MOD_m): per decenni quasi nulla in non-uniforme.
  Poi Williams (CCC 2011; J. ACM 2014): **NEXP ⊄ ACC0** — primo limite
  inferiore per l'intera classe ACC0 contro una classe uniforme grande.
- Il **metodo algoritmico** di Williams (STOC 2010 e segg.): un
  algoritmo per la soddisfacibilità dei circuiti di una classe C anche
  solo leggermente migliore della forza bruta implica limiti inferiori
  contro C per NEXP. Murray–Williams (2018) lo estendono a NQP.
- Contro i circuiti generali: il miglior limite inferiore esplicito
  resta di poco sopra il lineare (~3n porte per funzioni esplicite;
  dato di letteratura standard, qui riportato senza verifica puntuale
  del record corrente) — contro il super-polinomiale che servirebbe.

**DOVE SI È ROTTA.** Due muri. (a) Le negazioni: le tecniche che
dominano i circuiti monotoni muoiono appena si ammette il NOT — la
funzione di Tardos (1988), monotona e in P ma "simile" a CLIQUE sui
test di Razborov, mostra che il metodo di approssimazione non distingue
ciò che deve distinguere. (b) Le **prove naturali** (Razborov–Rudich,
1997): la maggior parte delle proprietà combinatorie usate per i limiti
inferiori è "naturale" — larga e decidibile in fretta — e se esistesse
per i circuiti generali romperebbe i generatori pseudocasuali, cioè la
crittografia standard. La famiglia deve inventare proprietà *non*
naturali, e non si sa come cercarle sistematicamente.

**STATO ATTUALE.** Attiva, ed è la famiglia con i progressi recenti più
solidi (metodo algoritmico; range avoidance — vedi Famiglia 7). Ma il
salto da classi ristrette (ACC0) a P/poly resta interamente aperto.

---

## Famiglia 3 — Complessità delle dimostrazioni

**IDEA DI FONDO.** Spostare la domanda sulle *prove*: un sistema di
dimostrazione proposizionale è una procedura di verifica polinomiale
delle tautologie. Cook & Reckhow (1979) provano che esiste un sistema
con prove tutte polinomiali **se e solo se NP = coNP**. Quindi limiti
inferiori super-polinomiali su *ogni* sistema separerebbero NP da coNP
— e dunque P da NP.

**RISULTATI VERI OTTENUTI.** Per i sistemi deboli, limiti veri e forti:
Haken (1985): il principio della piccionaia (PHP) richiede risoluzioni
esponenziali; limiti esponenziali per la risoluzione anche su formule
casuali e contraddizioni di Tseitin. Per Frege a profondità limitata:
limiti esponenziali (Ajtai; Krajíček–Pudlák–Woods; Pitassi–Beame–
Impagliazzo, anni '90). Gerarchie di simulazione tra sistemi
(risoluzione ⊂ cutting planes ⊂ Frege ⊂ Frege esteso) ben mappate.

**DOVE SI È ROTTA.** Al vertice: per **Frege** e **Frege esteso** —
i sistemi che corrispondono al ragionamento matematico ordinario —
non si conosce *nessun* limite inferiore super-polinomiale, dal 1979.
La famiglia sale una scala di sistemi sempre più forti e si ferma
sempre un gradino prima di quello che conta.

**STATO ATTUALE.** Attiva e in crescita, con un ponte nuovo verso i
circuiti: Pich & Santhanam (J. ACM, riportato 2026 nelle sintesi di
letteratura consultate) mostrano che un'implicazione generale dai
limiti inferiori sui sistemi di prova a quelli sui circuiti
implicherebbe a sua volta NEXP ⊄ P/poly — segno che le due famiglie si
stanno saldando. I limiti per la risoluzione, inoltre, sono limiti
reali sui risolutori SAT di tipo CDCL: teoria con ricaduta pratica.

---

## Famiglia 4 — Teoria della complessità geometrica (GCT)

**IDEA DI FONDO.** Mulmuley & Sohoni (2001, 2008) traducono il problema
algebrico di Valiant — il permanente non è un determinante di poco più
grande (VP_ws contro VNP) — in geometria: chiusure di orbite di
polinomi sotto l'azione di GL, da separare con *ostruzioni* tratte
dalla teoria delle rappresentazioni. È l'unico programma che aspira a
"conoscere" le tecniche algoritmiche note (matching, programmazione
lineare) invece di ignorarle — e che, usando la struttura algebrica,
dichiara di aggirare relativizzazione e algebrizzazione.

**RISULTATI VERI OTTENUTI.** Il programma ha prodotto matematica reale:
ostruzioni esplicite che danno limiti inferiori per il rango di bordo
del tensore di moltiplicazione matriciale (Bürgisser–Ikenmeyer: rango
di bordo ≥ 3m²/2 − 2); risultati sui coefficienti di Kronecker e di
plethysm come sottoprodotti; un ponte permanente tra complessità
algebrica, geometria algebrica e teoria delle rappresentazioni.

**DOVE SI È ROTTA.** La via maestra originale è chiusa: Ikenmeyer–
Panova (2016) e poi Bürgisser–Ikenmeyer–Panova (J. AMS, 2019) provano
che **le ostruzioni di occorrenza non esistono** nel regime utile
(n ≥ m^25): la congettura del 2001 su cui poggiava la strategia è
falsa. Restano le ostruzioni di *molteplicità*, più deboli da usare e
senza un piano altrettanto esplicito.

**STATO ATTUALE.** Attiva ma trasformata: da "strada verso P ≠ NP" a
programma di ricerca in geometria della complessità algebrica, con
orizzonte dichiarato di decenni e il passo decisivo (molteplicità)
ancora da costruire.

---

## Famiglia 5 — Complessità descrittiva e logica

**IDEA DI FONDO.** Caratterizzare le classi con la logica invece che
con le macchine: Fagin (1974) dimostra che NP = logica esistenziale
del second'ordine; Immerman e Vardi (1982–86) che P = logica del
prim'ordine con punto fisso minimo (FO(LFP)) su strutture ordinate.
Separare le classi diventerebbe separare due logiche.

**RISULTATI VERI OTTENUTI.** Le caratterizzazioni stesse, che sono
teoremi permanenti; l'intera teoria dei modelli finiti come sottoprodotto;
e uno strumento di diagnosi: è dall'interno di questa famiglia che
Immerman (2010) ha individuato gli errori nella parte logico-modellistica
del tentativo di Deolalikar (vedi Famiglia 8).

**DOVE SI È ROTTA.** La caratterizzazione di P richiede un *ordine*
sulle strutture; senza ordine, non si sa nemmeno se esista una logica
che cattura P (il "problema della logica per P", aperto dai tempi di
Gurevich). E le tecniche di località (Hanf–Gaifman), potenti per i
limiti inferiori logici, si applicano a frammenti deboli, non a FO(LFP)
intera: la logica che cattura P è troppo espressiva perché i suoi
propri strumenti la attacchino.

**STATO ATTUALE.** Ferma come attacco diretto; viva come linguaggio.
La famiglia sopravvive dentro la teoria dei modelli finiti e come
banco di prova critico dei tentativi altrui.

---

## Famiglia 6 — Approcci algebrici e algebrizzazione

**IDEA DI FONDO.** Aritmetizzare: tradurre i calcoli in polinomi e
usare l'algebra dove la combinatoria si ferma. È la tecnica delle
prove interattive e dei teoremi di verifica probabilistica.

**RISULTATI VERI OTTENUTI.** I più spettacolari degli anni Novanta:
IP = PSPACE (Lund–Fortnow–Karloff–Nisan, 1990; Shamir, 1992) e il
teorema PCP (Arora–Lund–Motwani–Sudan–Szegedy; Arora–Safra, 1992–98):
ogni prova in NP si riscrive in forma verificabile leggendone pochi
bit casuali. Queste tecniche *non* relativizzano — per un momento
sembrò la breccia.

**DOVE SI È ROTTA.** Aaronson & Wigderson (STOC 2008; TOCT 2009)
definiscono l'**algebrizzazione**: le tecniche algebriche note, nella
loro forma generale, relativizzano rispetto a oracoli "algebrizzati",
e esistono oracoli algebrici che danno risposte opposte a P contro NP.
Anche questa famiglia, da sola, non basta: è la terza barriera.

**STATO ATTUALE.** Trasformata in infrastruttura: il PCP e
l'aritmetizzazione vivono dentro la crittografia moderna, la
derandomizzazione e — indirettamente — il metodo algoritmico. Come
attacco diretto, ferma alla barriera del 2008.

---

## Famiglia 7 — Meta-complessità, crittografia e range avoidance

**IDEA DI FONDO.** Studiare la complessità dei problemi *sulla*
complessità: MCSP (data la tabella di verità di una funzione, ha un
circuito piccolo?), la complessità di Kolmogorov limitata nel tempo
K^t, e il problema di evitamento dell'intervallo (Avoid: dato un
circuito C : {0,1}ⁿ → {0,1}ⁿ⁺¹, trovare una stringa fuori dalla sua
immagine). Sono problemi "sul bordo" di NP: abbastanza autoriferiti da
sfuggire, forse, alle barriere classiche.

**RISULTATI VERI OTTENUTI.**
- **Liu & Pass (FOCS 2020):** le funzioni unidirezionali — fondamento
  di tutta la crittografia a chiave privata — esistono **se e solo se**
  K^t è lievemente difficile in media. Prima caratterizzazione esatta
  della crittografia tramite un problema naturale di meta-complessità.
- **Hirahara (FOCS 2022):** NP-durezza, sotto riduzioni randomizzate,
  di MCSP *parziale* (MCSP*) e dell'apprendimento di programmi — un
  problema aperto dai tempi di Levin. Hirahara (2023, atti STOC):
  caratterizzazione delle funzioni unidirezionali tramite NP-durezza
  della complessità di Kolmogorov distribuzionale.
- **Hirahara (2025):** NP-durezza di MCSP pieno, ma *sotto assunzioni*
  plausibili e ben studiate (sistemi di prova witness-indistinguishable
  subesponenzialmente sicuri; limiti inferiori su circuiti non
  deterministici) — la prima evidenza di questo tipo, non ancora
  incondizionata.
- **Range avoidance → limiti inferiori (2023–24):** Chen–Hirahara–Ren
  danno un algoritmo single-valued in FS2P per Avoid e ne ricavano
  **S₂E ⊄ SIZE[2ⁿ/n]** — dimensione di circuito quasi massima per una
  classe uniforme, primo miglioramento incondizionato del tipo dai
  tempi di Kannan (1983). Li (ECCC 2023; arXiv 2023) semplifica ed
  estende a tutti gli n, con corollari su costruzioni esplicite
  (grafici di Ramsey, matrici rigide, generatori pseudocasuali).
  Korten & Pitassi (FOCS 2024) collegano Avoid al principio di
  ordinamento lineare e ne fissano i limiti (niente estensione ad
  Avoid "forte" in FP^Σ₂). Huang–Li–Zhong (ECCC 2025) danno
  caratterizzazioni complete per classi ristrette (AC0, NC0, formule).
- Radice storica: Kabanets & Cai (2000) definiscono MCSP e ne
  mostrano i legami con le prove naturali; Murray–Williams e
  altri collegano MCSP ai limiti inferiori.

**DOVE SI È ROTTA.** Non (ancora) rotta — ma con due avvertenze
oneste. (a) I risultati sono *condizionati o parziali*: MCSP pieno
NP-duro incondizionatamente resta aperto; le caratterizzazioni di
Liu–Pass spostano la domanda, non la chiudono. (b) I limiti inferiori
via Avoid riguardano classi esponenziali (S₂E), non NP: la discesa
verso il basso è tutta da fare.

**STATO ATTUALE.** La famiglia più attiva degli ultimi sei anni —
programma dedicato al Simons Institute (2023), risultati a FOCS/STOC
ogni anno. È, a lettura di questo Scout, il fronte dove la probabilità
di un progresso reale nel prossimo decennio è più alta.

---

## Famiglia 8 — Tentativi "annunciati" e falliti

**IDEA DI FONDO.** Non una famiglia di tecniche ma una categoria
storica: manoscritti che annunciano la soluzione completa, esaminati —
e confutati — in pubblico. Sono dati, non pettegolezzi: mostrano dove
cadono gli argomenti che *sembrano* giusti.

**RISULTATI VERI OTTENUTI.** Nessuna dimostrazione; in compenso, due
casi-studio perfetti e una lista di controllo (Aaronson, "Eight signs
a claimed P≠NP proof is wrong", 2010) che il laboratorio adotta:
il primo test è sempre — *perché l'argomento non "dimostra" anche che
2-SAT o XOR-SAT, che sono in P, sono difficili?*

**I DUE CASI.**
- **Deolalikar (agosto 2010).** Ricercatore HP Labs; manoscritto di
  ~100 pagine che combinava complessità descrittiva (FO(LFP)) e fisica
  statistica (struttura dello spazio delle soluzioni di k-SAT).
  Confutazione in giorni, in pubblico (blog di Lipton, di Aaronson,
  wiki collettivo): (1) l'argomento sulla struttura delle soluzioni,
  se valido, varrebbe anche per XOR-SAT, che è in P — "dimostra
  troppo"; (2) Immerman individua due errori precisi nella parte di
  teoria dei modelli finiti (stadi del punto fisso non
  necessariamente invarianti per ordine; uso della località di
  Gaifman). Consenso: lacuna fatale; il problema resta aperto.
- **Blum (agosto 2017).** Norbert Blum (Bonn), specialista vero di
  circuiti monotoni: estendeva gli approssimatori CNF-DNF di Berg–
  Ulfberg (il metodo di Razborov per CLIQUE monotono) ai circuiti
  *non* monotoni. La funzione di Tardos — monotona, in P, ma che
  l'argomento avrebbe classificato come difficile — confuta
  l'estensione (errore puntuale nel Teorema 6, individuato nella
  discussione pubblica). Blum ritira il manoscritto in poche
  settimane, con una nota esplicita: "The proof is wrong." È il modo
  corretto di fallire, e il registro lo nota con rispetto.

**STATO ATTUALE.** Il catasto continua: Woeginger ha catalogato per
anni oltre un centinaio di tentativi annunciati (in entrambe le
direzioni, e alcuni di "indecidibilità"). Nessuno ha superato la
revisione. La lezione per il laboratorio è operativa: ogni nostro
eventuale argomento futuro passa prima dai test di Aaronson e dal
controllo XOR-SAT.

---

## Tabella cronologica essenziale, 1971 → oggi

| Anno | Evento |
|---|---|
| 1971 | Cook: SAT è NP-completo; il problema è posto |
| 1972 | Karp: 21 problemi NP-completi — la rete delle riduzioni |
| 1973 | Levin: versione indipendente in URSS |
| 1974 | Fagin: NP = logica esistenziale del second'ordine |
| 1975 | Baker–Gill–Solovay: barriera della relativizzazione |
| 1979 | Cook–Reckhow: sistemi di prova ↔ NP vs coNP; Valiant: permanente vs determinante |
| 1985 | Razborov: CLIQUE monotono esponenziale; Haken: PHP esponenziale in risoluzione |
| 1986 | Håstad: lemma di commutazione, limiti esponenziali per AC0 |
| 1990–92 | IP = PSPACE; teorema PCP — l'era algebrica |
| 1997 | Razborov–Rudich: barriera delle prove naturali |
| 2000 | Clay: P contro NP tra i Problemi del Millennio (premio 1.000.000 $) |
| 2001–08 | Mulmuley–Sohoni: GCT I e II |
| 2008 | Aaronson–Wigderson: barriera dell'algebrizzazione |
| 2010 | Tentativo Deolalikar, confutato in pubblico in giorni |
| 2011 | Williams: NEXP ⊄ ACC0 (metodo algoritmico) |
| 2016–19 | Niente ostruzioni di occorrenza in GCT (Ikenmeyer–Panova; Bürgisser–Ikenmeyer–Panova) |
| 2017 | Tentativo Blum, ritirato dall'autore in settimane |
| 2020 | Liu–Pass: funzioni unidirezionali ⟺ K^t difficile in media |
| 2022–23 | Hirahara: MCSP parziale NP-duro; caratterizzazioni crittografiche |
| 2023–24 | Range avoidance: S₂E richiede circuiti quasi massimi (Chen–Hirahara–Ren; Li) |
| 2025 | Hirahara: NP-durezza di MCSP sotto assunzioni plausibili |

*(20 righe; selezione dichiarata, non esaustiva.)*

---

## TERRENO LIBERO — angoli meno esplorati (lettura, non censimento)

*Avvertenza obbligatoria: quanto segue è la lettura incrociata di
questo Scout sulle fonti consultate per questa mappa — survey,
programmi di conferenze, abstract recenti. "Meno esplorato" significa
"poco presente nelle fonti lette", non "mai toccato da nessuno". È
materia prima per Spark, non un giudizio della comunità.*

1. **Meta-complessità × complessità descrittiva.** Le caratterizzazioni
   logiche (Famiglia 5) sono state applicate alle classi classiche,
   quasi mai ai problemi meta: esiste una caratterizzazione logica
   naturale di MCSP o di K^t? Se MCSP avesse una forma logica
   "semplice", la sua NP-durezza potrebbe diventare attaccabile con
   strumenti di località in un regime dove non sono ancora stati
   provati. Incrocio quasi assente nelle survey lette.
2. **Range avoidance × complessità delle dimostrazioni.** Avoid è un
   problema di ricerca totale (TFNP): i suoi limiti e algoritmi sono
   studiati in chiave circuiti, molto meno in chiave *sistemi di
   prova* — quali sistemi dimostrano efficientemente i principi di
   evitamento, e cosa implicherebbe un limite inferiore lì? Il ponte
   Pich–Santhanam (2026) tra prove e circuiti rende l'incrocio più
   promettente di quanto fosse cinque anni fa.
3. **GCT × meta-complessità.** I coefficienti di Kronecker — il cuore
   computazionale delle ostruzioni di molteplicità — sono a loro volta
   oggetti di complessità poco caratterizzati in chiave meta: la
   difficoltà di *decidere* se un coefficiente è positivo è un problema
   sul bordo tra le due famiglie, trattato dai due lati separatamente
   e quasi mai insieme.
4. **Il metodo algoritmico sotto ACC0, verso TC0 — con dati empirici
   dichiarati.** Il passaggio ACC0 → TC0 è *il* problema aperto
   dichiarato della Famiglia 2. L'angolo meno battuto non è teorico ma
   strumentale: nessuno, nelle fonti lette, mantiene un registro
   pubblico e riproducibile di esperimenti computazionali su piccola
   scala (soglie di fase, comportamento dei risolutori, dimensione
   effettiva delle prove di risoluzione su istanze dichiarate) pensato
   come *palestra documentata* verso quel salto. È esattamente il tipo
   di banco che un laboratorio piccolo può tenere meglio di un gruppo
   grande: costa poco, non promette nulla, e accumula intuizione
   verificabile. (È anche, onestamente, l'unico angolo di questa
   lista alla portata delle nostre forze attuali.)

---

## Fonti principali consultate

- Clay Mathematics Institute, *P vs NP Problem* (pagina ufficiale).
- S. Arora, B. Barak, *Computational Complexity: A Modern Approach*
  (incl. addendum web su Williams 2011).
- L. Fortnow, *The status of the P versus NP problem*, Comm. ACM 2009.
- W. I. Gasarch, *The third P =? NP poll*, SIGACT News 2019.
- Y. Liu, R. Pass, *On one-way functions and Kolmogorov complexity*,
  FOCS 2020 (arXiv:2009.11514).
- S. Hirahara, *NP-hardness of learning programs and partial MCSP*,
  FOCS 2022; *NP-hardness of the Minimum Circuit Size Problem from
  well-studied assumptions*, 2025.
- L. Chen, S. Hirahara, H. Ren, lavori su range avoidance e
  S₂E ⊄ SIZE[2ⁿ/n], 2023–24; Z. Li, *Symmetric exponential time
  requires near-maximum circuit size*, ECCC TR23-156 / arXiv:2310.17762;
  O. Korten, T. Pitassi, *Strong vs. weak range avoidance*, FOCS 2024;
  S. Huang, X. Li, Y. Zhong, *Range avoidance and remote point*, ECCC 2025.
- R. Williams, *Non-uniform ACC circuit lower bounds*, CCC 2011 /
  J. ACM 2014.
- P. Bürgisser, C. Ikenmeyer, G. Panova, *No occurrence obstructions
  in geometric complexity theory*, J. AMS 2019 (arXiv:1604.06431).
- S. Aaronson, *Eight signs a claimed P≠NP proof is wrong*, 2010;
  MIT News, *3 questions: P vs. NP*, 2010; R. J. Lipton, blog
  *Gödel's Lost Letter and P=NP* (analisi di Immerman su Deolalikar;
  ritiro di Blum, 2017; arXiv:1708.03486, ritirato).
- Simons Institute, *Meta-Complexity program* (blog e materiali, 2023).

*Fine della mappa. Voce di registro corrispondente: 002 (12/12/2026).*
