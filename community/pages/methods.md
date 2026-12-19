# Lattice field theory and scientific computing
A simulation gives you a finite set of numbers on a finite grid. How would you demonstrate that the scale dependence belongs to the field theory?

## First encounter
Draw the same periodic interval with eight and sixteen sites. Double the number of sites once at fixed spacing and once at fixed physical length. Only one construction changes the physical box. Write down the smallest allowed momentum in both cases.

## Read across the field
- [Cheng and collaborators](https://arxiv.org/abs/1404.0984) illustrate how cutoff effects complicate step scaling in a gauge theory. Transfer their question about extrapolation, keeping the scalar observable distinct.
- [Wolff](https://arxiv.org/abs/hep-lat/0306017) develops Monte Carlo error analysis. Explain why ten thousand saved configurations might yield only a handful of precise measurements of a slow mode.
- [Albergo, Kanwar and Shanahan](https://arxiv.org/abs/1904.12072) demonstrate learned proposals for lattice sampling. Identify the target distribution and the correction step before reading the timing plot.

## From class to research
Begin with [a free-field exercise](lattice.md). Continue to [the sampling clinic](sampling.md) for questions of algorithm design. The [Paper I research plan](paper.md) and its [tilt calculation](tilt.md) are advanced applications of these ideas.

## Reproduce this calculation
Separate enlarging the physical box from refining the lattice. Print N, L and the smallest nonzero continuum momentum 2π/L.

Source · [Appendix B.2](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/observables.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import pi
for n,a in [(8,1), (16,1), (16,0.5)]:
    print(n, n*a, round(2*pi/(n*a),6))
PY
```
Expected output
```
8 8 0.785398
16 16 0.392699
16 8.0 0.785398
```
Validation · Matched the displayed output on Python 3.12.16. Only the middle row doubles the physical extent. The lattice momentum used in (B.1) also depends on a.
Open question · Which pair should share the bare action in a step-scaling measurement?
