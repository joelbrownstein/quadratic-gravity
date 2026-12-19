# Journal club | Who belongs in the asymptotic Hilbert space?
Strip tensor projectors and overall normalization from a Euclidean spin-two denominator. For M² positive,
```
M² / [p²(p²+M²)] = 1/p² − 1/(p²+M²).
```
The same subtraction that softens the large-momentum behavior gives opposite residues. Count powers at large p. Then restore the source contractions before assigning a physical interpretation.

## Two speakers and a referee
- Speaker A specifies a Lorentzian contour and the proposed asymptotic states. Draw the poles before and after dressing.
- Speaker B selects a forward amplitude and writes the intermediate-state sum used to test the optical theorem. Which states have been excluded, and why?
- The referee asks what causal response a localized source would produce under that prescription. Record any assumption about widths, time ordering or analytic continuation.

Compare the proposal in [Unitarity, stability and loops of unstable ghosts](https://arxiv.org/abs/1908.02416) with the treatment in the review linked from [the running group](running.md). A Euclidean scalar simulation omits this tensor channel. Keep this question open even if the scalar experiment succeeds.

## Reproduce this calculation
Set M² = 4 and compare the factored propagator with its partial fractions. Print both expressions after multiplying by the fourth power of momentum.

Source · [§3.3](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/parent_theory.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for p in (1,10,100):
    q = p*p
    direct = 4/(q*(q+4))
    split = 1/q-1/(q+4)
    print(f'{p} {q*q*direct:.5f} {q*q*split:.5f}')
PY
```
Expected output
```
1 0.80000 0.80000
10 3.84615 3.84615
100 3.99840 3.99840
```
Validation · Matched the displayed output on Python 3.12.16. The scaled expressions approach four. The relative residue sign explains the cancellation, while the state prescription remains open.
Open question · At what momentum does subtracting two nearly equal floating-point numbers spoil the agreement?
