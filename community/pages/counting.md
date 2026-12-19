# Power counting | Why four derivatives?
Take a connected graph of a pure metric theory in four dimensions. Choose a gauge and field variables in which the propagators under consideration fall as p⁻⁴ and the interaction vertices carry at most four derivatives. Let I count internal lines, L loops, and Vᵈ vertices with d derivatives.
```
D = 4L − 4I + Σ d Vᵈ
L = I − Σ Vᵈ + 1
D = 4 − Σ (4 − d) Vᵈ
```
Thus graphs made only from four-derivative vertices have superficial degree at most four, independent of loop number. Insert one Einstein vertex and the bound drops to two. Insert a cosmological vertex and it drops to zero.

## Change one assumption
Repeat the count with p⁻² propagators and two-derivative vertices. Use I − V = L − 1. The result is D = 2L + 2. A potential two-loop counterterm now has six derivatives. Why is this a bound rather than a proof of a nonzero divergence?

## What is missing from the proof?
The metric expansion has arbitrarily many legs. A derivative bound alone does not reduce these to finitely many independent couplings. Gauge fixing, ghost contributions, identities from diffeomorphism symmetry and the treatment of subdivergences matter. Read [Stelle](https://doi.org/10.1103/PhysRevD.16.953) for the renormalizability argument. Compare with [Donoghue](https://arxiv.org/abs/gr-qc/9405057) on low-energy predictions.

## Check your intuition
Adding only R² leaves an independent tensor channel without the assumed improvement about flat space. State precisely where the counting above would cease to apply. Continue to [the curvature basis](basis.md).

## Reproduce this calculation
Compare the superficial degree of divergence at one, two and three loops. Use three vertices, I = L + V − 1, and maximal derivative order at each vertex.

Source · [§3.1](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/parent_theory.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for loops in (1, 2, 3):
    V = 3
    I = loops + V - 1
    print(loops, *(4*loops-d*I+d*V for d in (2, 4)))
PY
```
Expected output
```
1 4 4
2 6 4
3 8 4
```
Validation · Matched the displayed output on Python 3.12.16. Columns give loop order, Einstein counting and four-derivative counting. Individual diagrams may cancel.
Open question · What happens if one four-derivative vertex is replaced by an Einstein vertex?
