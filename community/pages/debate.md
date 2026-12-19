# Journal club | What is physical running?
Four groups each get one paper and five minutes. Put the same four headings on the board for everyone. What quantity is differentiated? What is held fixed? Is the object on shell? What dependence on gauge or field variables remains?

## The reading sequence
- [Buccio, Donoghue, Menezes and Percacci](https://arxiv.org/abs/2403.02397) argue for a different momentum dependence from conventional subtraction-scale running. Identify the proposed observable.
- [Kawai and Ohta](https://arxiv.org/abs/2505.16578) examine the scale choice. Work their objection through the [two-logarithm example](running.md).
- [Buccio, de Brito and Parente](https://arxiv.org/abs/2507.15835) calculate gauge dependence. Track exactly which local coefficients are tested.
- [Salvio, Strumia and Vitti](https://arxiv.org/abs/2507.08803) investigate infrared enhancement. Ask whether one redefinition could absorb the logs in two different processes.

## Chair’s challenge
Give each team the same result from a hypothetical finite-volume Euclidean scalar experiment. Which of the claims above could it test? Identify the missing external states, matching and tensor dynamics wherever the answer is uncertain.

## Deliverable
Leave one row per paper with an equation number, its conventions and a worked limit in which two groups agree. Record unresolved differences separately. An agreement about a counterterm may coexist with disagreement about an amplitude.

## Reproduce this calculation
Give two toy processes a shared ultraviolet logarithm but different mass-dependent terms. Compare slopes with respect to log Q at fixed mass.

Source · [§3.2](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/parent_theory.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import log
for b in (0.01, -0.02):
    def A(Q):
        return 0.03*log(Q**2)+b*log((Q/3)**2)
    print(f'{(A(2)-A(1))/log(2):.3f}')
PY
```
Expected output
```
0.080
0.020
```
Validation · Matched the displayed output on Python 3.12.16. The slopes differ despite a common first term. This counterexample illustrates process dependence and does not resolve the gravity literature.
Open question · Which pieces of a measured slope can a universal coupling absorb?
