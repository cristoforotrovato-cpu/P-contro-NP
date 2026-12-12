# ESPERIMENTO 001 — Il muro esponenziale

*Laboratorio P contro NP · eseguito il 12/12/2026 · script:
`esperimento-001-muro-esponenziale.py` · dati grezzi:
`esperimento-001-risultati.csv`*

## Ipotesi

Su istanze 3-SAT casuali, al crescere del numero di variabili n:

- il tempo di **ricerca** di una soluzione con forza bruta cresce in
  modo esponenziale (lo spazio degli assegnamenti è 2^n);
- il tempo di **verifica** di un assegnamento completo resta
  polinomiale — qui: lineare, una scansione di tutte le clausole;
- quindi il **rapporto** ricerca/verifica esplode con n: è
  l'asimmetria "verificare è facile, trovare è difficile" resa
  misurabile su piccola scala.

## Metodo

- Istanze 3-SAT casuali uniformi (3 letterali distinti per clausola,
  segno equiprobabile), rapporto clausole/variabili = **4,26**, vicino
  alla soglia di fase SAT/UNSAT (~4,26), dove le istanze casuali sono
  in media le più dure.
- Seme del generatore dichiarato: **20261212**. Per ogni n: **7
  istanze**, si riportano le **mediane**.
- Ricerca: **forza bruta con backtracking e potatura banale** —
  variabili assegnate in ordine fisso; un ramo si taglia quando una
  clausola è già falsificata dall'assegnamento parziale. Nessuna
  propagazione unitaria, nessuna euristica, nessun apprendimento.
  Dichiarato nel docstring dello script: *non è un solver intelligente*.
- Verifica: scansione completa delle clausole su un assegnamento
  completo (la soluzione trovata se l'istanza è SAT; un assegnamento
  qualsiasi se UNSAT — il costo di verifica è lo stesso). Misurata a
  lotti di 2000 ripetizioni e divisa, perché una singola verifica dura
  microsecondi.
- Si contano anche i **nodi di ricerca** mediani: una misura
  indipendente dalla velocità della macchina.

## Risultati (numeri reali dell'esecuzione del 12/12/2026)

| n variabili | clausole | istanze SAT (su 7) | tempo ricerca mediano (s) | nodi mediani | tempo verifica mediano (s) | rapporto ricerca/verifica |
|---|---|---|---|---|---|---|
| 10 | 43 | 7 | 0,000421 | 36 | 6,31e-06 | 67 |
| 12 | 51 | 6 | 0,001555 | 110 | 7,61e-06 | 204 |
| 14 | 60 | 6 | 0,005254 | 326 | 8,52e-06 | 617 |
| 16 | 68 | 6 | 0,008725 | 450 | 1,04e-05 | 838 |
| 18 | 77 | 6 | 0,009477 | 401 | 1,13e-05 | 841 |
| 20 | 85 | 6 | 0,015762 | 644 | 1,22e-05 | 1.289 |
| 22 | 94 | 7 | 0,026067 | 1.009 | 1,36e-05 | 1.920 |
| 24 | 102 | 5 | 0,133816 | 4.521 | 1,44e-05 | 9.279 |
| 26 | 111 | 5 | 0,196058 | 6.179 | 1,64e-05 | 11.951 |
| 28 | 119 | 4 | 0,515318 | 14.504 | 1,74e-05 | 29.538 |

Lettura dei numeri:

- **La verifica cresce linearmente**, come previsto: da 6,3 a 17,4
  microsecondi mentre l'istanza quasi triplica (43 → 119 clausole).
  È il comportamento di P, in miniatura.
- **La ricerca cresce per moltiplicazione, non per addizione**: i nodi
  mediani passano da 36 (n = 10) a 14.504 (n = 28) — un fattore ~400
  per meno di un triplo di variabili; tra n = 22 e n = 28 i nodi si
  moltiplicano per ~14. Il tempo mediano segue: da 0,4 millisecondi a
  mezzo secondo.
- **Il rapporto ricerca/verifica passa da 67 a 29.538.** A n = 28
  verificare costa già trentamila volte meno che cercare — con la
  forza bruta. L'asimmetria non è un'opinione: qui è una tabella.

## Lettura onesta — cosa questo esperimento NON mostra

- **Le istanze sono minuscole.** A n ≤ 28 il "muro" si intuisce appena:
  la forza bruta chiude tutto in meno di un secondo e le mediane sono
  rumorose (a n = 18 i nodi mediani sono *meno* che a n = 16: rumore
  statistico su 7 istanze, e le istanze SAT escono alla prima soluzione
  trovata). Per vedere il muro vero servirebbero n molto più grandi —
  ma è esattamente il punto: con la forza bruta, n grandi non si
  possono nemmeno misurare.
- **I solver moderni fanno molto meglio.** Un solver CDCL con
  propagazione unitaria, euristiche di branching e apprendimento di
  clausole risolve istanze casuali da centinaia di variabili, e istanze
  industriali strutturate da milioni. Questo esperimento misura
  l'asimmetria *grezza* tra cercare alla cieca e verificare — la forma
  intuitiva del problema — non lo stato dell'arte della risoluzione
  SAT, e non dimostra nulla su P contro NP: la forza bruta è lenta per
  costruzione, e che esista o no un algoritmo *intelligente*
  polinomiale è esattamente la domanda aperta.
- I tempi assoluti dipendono dalla macchina; i nodi mediani e il
  rapporto sono le quantità da confrontare tra esecuzioni diverse.

## Come riprodurlo

```sh
cd ~/workspace/p-vs-np
python3 esperimento-001-muro-esponenziale.py
```

Un comando, solo libreria standard. Rigenera la tabella a schermo e
`esperimento-001-risultati.csv` (i tempi assoluti varieranno con la
macchina; l'andamento e i nodi no, a parità di seme).
