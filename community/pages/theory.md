# Quantum field theory and renormalization
Which predictions survive a change in resolution? Imagine giving two groups the same long-distance measurements and different ultraviolet regulators. Before either group computes a loop, what must they agree to hold fixed?

## Start at the board
- [Power counting](counting.md) — derive why four derivatives change the superficial divergence of a graph.
- [The coupling dictionary](basis.md) — translate curvature invariants and recover the sign conventions of manuscript §3.2.
- [Which scale moved?](running.md) — distinguish a subtraction scale from an external momentum.
- [From a beta function to a measurement](flow.md) — predict a finite change in scale and identify the regime where the prediction fails.

## Research seminar
- [Does the perfect square survive?](identity.md) — make the four-point vertex an independent test.
- [A disagreement about running](debate.md) — compare arguments from four papers on the same blackboard.
- [How far does an effective action reach?](effective.md) — decide what the derivative expansion can tell us about a pole.

## Reading route
Start with [Stelle’s 1977 paper](https://doi.org/10.1103/PhysRevD.16.953) and [Salvio’s review](https://arxiv.org/abs/1804.09944). For the probability question, the optional [pole seminar](poles.md) separates state prescriptions from ultraviolet power counting. For calculations, take a proposed coupling to the [lattice group](methods.md).

## Reproduce this calculation
Count mass dimensions of σ and the coefficient of (∂σ)² with a four-derivative kinetic term.

Source · [Eq. (4.1)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/model.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for d in (3, 4, 5):
    field = (d-4)/2
    print(d, field, d-2*(1+field))
PY
```
Expected output
```
3 -0.5 2.0
4 0.0 2.0
5 0.5 2.0
```
Validation · Matched the displayed output on Python 3.12.16. The coefficient has dimension two in every row. Power counting alone cannot fix its value.
Open question · Which symmetry would be needed to forbid this term?
