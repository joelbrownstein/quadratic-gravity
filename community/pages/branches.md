# Black-hole branches | Three meanings of an instability
Begin with a static solution, perturb it, and ask what an observer would see. At each stage name the time coordinate, boundary conditions and degrees of freedom.

## A mode on paper
Use the convention exp(−iωt). Write ω = ωR + iωI. A positive ωI means exponential growth. If a numerical code instead uses exp(+iωt), the same mode must be reported with a different sign. Check this before classifying a table of frequencies.

## Three questions to keep separate
- Does the Euclidean action have a negative direction at a thermal saddle? Specify the ensemble, boundary conditions and allowed variations.
- Does a Lorentzian disturbance grow with time? Specify ingoing horizon and asymptotic conditions appropriate to the mode.
- What geometry results after nonlinear evolution? A growing linear mode alone cannot select an endpoint.

## Read and reproduce
Compare the static construction of [Lü and collaborators](https://arxiv.org/abs/1502.01028) with the perturbation analysis of [Held and Zhang](https://arxiv.org/abs/2209.01867). Mark the intersection of the branches and the unstable side in the units used in each paper. Convert rₕm₂ to GMm₂ only where rₕ = 2GM is justified.

## Open question
If the unstable mode exists, which class of initial data excites it? Bring one source model and one observable to the [waveform clinic](wave.md).

## Reproduce this calculation
Read the three recorded W2 threshold estimates. Check the conversion from μ = GMm₂ to p = 2μ and the spread across solver settings.

Source · [§7.2](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [W2 data](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/notes/validation/w2_massive_spectrum.json) · [Solver](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/scripts/weyl_ringdown/w2_massive.py) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Run from the folder containing main.tex in [the source ZIP](https://github.com/joelbrownstein/quadratic-gravity/archive/aa39aa6e865b92fb3e04544558a0e21237bf73bc.zip) or a checkout of that revision.
```
python3 - <<'PY'
import json
with open('notes/validation/w2_massive_spectrum.json') as f:
    rows = json.load(f)['radial_zero_mode_threshold']
mu = [r['mu_critical'] for r in rows]
assert all(abs(r['p_critical']-2*u)<1e-12 for r,u in zip(rows,mu))
print(len(mu), round(mu[-1],8), round(2*mu[-1],8))
print(f'{max(mu)-min(mu):.3e}')
PY
```
Expected output
```
3 0.4380802 0.8761604
1.049e-09
```
Validation · Matched the displayed output on Python 3.12.16. This audits a recorded monopole threshold. The spread diagnoses sensitivity to settings and is not a statistical confidence interval.
Open question · Which boundary change would best test the stability of this zero mode?
