#!/usr/bin/env python3
"""
ESPERIMENTO 001 — Il muro esponenziale (Laboratorio P contro NP)

Cosa misura questo script:
  (a) il tempo di RICERCA di una soluzione di un'istanza 3-SAT casuale,
      con forza bruta + backtracking semplice;
  (b) il tempo di VERIFICA di un assegnamento completo dato.

Metodo di ricerca — dichiarazione onesta:
  è FORZA BRUTA con potatura banale, NON un solver intelligente.
  Si assegnano le variabili in ordine fisso (x0, x1, ..., xn-1); a ogni
  nodo si controllano tutte le clausole: se una clausola è già
  falsificata dall'assegnamento parziale (tutti i suoi letterali
  assegnati e falsi), il ramo viene tagliato. Nessuna propagazione
  unitaria, nessuna euristica di scelta delle variabili, nessun
  apprendimento di clausole. I solver SAT moderni (DPLL/CDCL con
  euristiche) fanno ordini di grandezza meglio: questo esperimento
  mostra l'ASIMMETRIA GREZZA tra cercare e verificare, non lo stato
  dell'arte dei solver.

Istanze: 3-SAT casuale uniforme, rapporto clausole/variabili = 4.26
  (vicino alla soglia di fase SAT/UNSAT ~4.26, dove le istanze casuali
  sono in media le più dure). Seme dichiarato: 20261212.
  Per ogni n: 7 istanze, si riportano le MEDIANE.

Riproduci con:  python3 esperimento-001-muro-esponenziale.py
Output: tabella a schermo + esperimento-001-risultati.csv
Solo libreria standard.
"""

import csv
import random
import statistics
import sys
import time

sys.setrecursionlimit(1_000_000)

SEME = 20261212
RAPPORTO = 4.26            # clausole / variabili, soglia di fase ~4.26
ISTANZE_PER_N = 7
N_VALORI = [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]
LIMITE_NODI = 50_000_000   # tetto di sicurezza per istanza
RIPETIZIONI_VERIFICA = 2000  # la verifica è rapidissima: si misura a lotti


def genera_istanza(n, m, rng):
    """3-SAT casuale uniforme: m clausole, 3 variabili distinte ciascuna,
    ogni letterale negato con probabilità 1/2.
    Un letterale è un intero: v >= 0 significa x_v, ~v significa ¬x_v."""
    clausole = []
    for _ in range(m):
        variabili = rng.sample(range(n), 3)
        clausole.append(tuple(
            v if rng.random() < 0.5 else ~v for v in variabili))
    return clausole


def verifica(clausole, assegnamento):
    """Verifica completa: True se l'assegnamento soddisfa ogni clausola.
    Costo: una scansione di tutte le clausole — lineare nella dimensione
    dell'istanza (polinomiale, anzi lineare)."""
    for clausola in clausole:
        soddisfatta = False
        for lit in clausola:
            v = lit if lit >= 0 else ~lit
            if assegnamento[v] == (1 if lit >= 0 else 0):
                soddisfatta = True
                break
        if not soddisfatta:
            return False
    return True


def cerca(clausole, n):
    """Forza bruta con backtracking e potatura banale (vedi docstring).
    Ritorna (esito, assegnamento_o_None, nodi_esplorati, censito)."""
    assegnamento = [-1] * n
    nodi = [0]

    def clausola_falsificata(clausola):
        for lit in clausola:
            v = lit if lit >= 0 else ~lit
            if assegnamento[v] == -1:
                return False            # ancora aperta: non potare
            if assegnamento[v] == (1 if lit >= 0 else 0):
                return False            # già soddisfatta
        return True                     # tutti assegnati e falsi: pota

    def backtrack(i):
        nodi[0] += 1
        if nodi[0] > LIMITE_NODI:
            return None                 # censito: tetto raggiunto
        if i == n:
            return True
        for valore in (0, 1):
            assegnamento[i] = valore
            if not any(clausola_falsificata(c) for c in clausole):
                esito = backtrack(i + 1)
                if esito:
                    return esito
            assegnamento[i] = -1
        return False

    esito = backtrack(0)
    if esito is None:
        return None, None, nodi[0], True
    if esito:
        return True, list(assegnamento), nodi[0], False
    return False, None, nodi[0], False


def tempo_verifica(clausole, assegnamento):
    """Tempo mediano di UNA verifica completa, misurato a lotti."""
    t0 = time.perf_counter()
    for _ in range(RIPETIZIONI_VERIFICA):
        verifica(clausole, assegnamento)
    t1 = time.perf_counter()
    return (t1 - t0) / RIPETIZIONI_VERIFICA


def main():
    rng = random.Random(SEME)
    righe = []
    print(f"Esperimento 001 — muro esponenziale | seme {SEME} | "
          f"rapporto clausole/variabili {RAPPORTO} | "
          f"{ISTANZE_PER_N} istanze per n, mediane")
    print(f"{'n':>4} {'claus.':>7} {'SAT':>4} {'t_ricerca_med (s)':>18} "
          f"{'nodi_med':>12} {'t_verifica_med (s)':>19} {'rapporto':>12}")
    for n in N_VALORI:
        m = round(RAPPORTO * n)
        t_ricerche, t_verifiche, nodi_lista, sat = [], [], [], 0
        for _ in range(ISTANZE_PER_N):
            clausole = genera_istanza(n, m, rng)
            t0 = time.perf_counter()
            esito, assegnamento, nodi, censito = cerca(clausole, n)
            t1 = time.perf_counter()
            if censito:
                print(f"  [n={n}: istanza censita al tetto di "
                      f"{LIMITE_NODI} nodi — esclusa dalle mediane]",
                      file=sys.stderr)
                continue
            t_ricerche.append(t1 - t0)
            nodi_lista.append(nodi)
            if esito:
                sat += 1
                candidato = assegnamento
            else:
                # UNSAT: per la verifica si usa un assegnamento completo
                # qualsiasi — il costo di verifica è lo stesso (una
                # scansione); qui si verifica tutto-vero, che fallisce.
                candidato = [1] * n
            t_verifiche.append(tempo_verifica(clausole, candidato))
        med_ric = statistics.median(t_ricerche)
        med_ver = statistics.median(t_verifiche)
        med_nodi = statistics.median(nodi_lista)
        rapporto = med_ric / med_ver if med_ver > 0 else float("inf")
        print(f"{n:>4} {m:>7} {sat:>4} {med_ric:>18.6f} "
              f"{med_nodi:>12.0f} {med_ver:>19.2e} {rapporto:>12.0f}")
        righe.append({
            "n_variabili": n,
            "n_clausole": m,
            "istanze": len(t_ricerche),
            "istanze_sat": sat,
            "tempo_ricerca_mediano_s": f"{med_ric:.6f}",
            "nodi_ricerca_mediani": f"{med_nodi:.0f}",
            "tempo_verifica_mediano_s": f"{med_ver:.3e}",
            "rapporto_ricerca_su_verifica": f"{rapporto:.0f}",
        })
    with open("esperimento-001-risultati.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(righe[0].keys()))
        writer.writeheader()
        writer.writerows(righe)
    print("\nRisultati salvati in esperimento-001-risultati.csv")


if __name__ == "__main__":
    main()
