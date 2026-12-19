# Matching notebook | Two universes with the same expansion
Suppose a control model and a candidate infrared theory agree on H(z). Does that fix the growth of structure? Identify what fixes the force law for matter in each model.

## A deliberately limited comparison
For pressureless conserved matter on subhorizon scales in a quasi-static parameterization, let primes denote derivatives with respect to log a. Set μeff = 1 for the GR baseline with smooth dark energy.
```
D″ + (2 + H′/H) D′ − (3/2) Ωm(a) μeff(k,a) D = 0
```
Recover D proportional to a for Einstein–de Sitter. Holding the expansion, matter density and initial conditions fixed, perturb μeff over a finite interval. Report the change in D and its logarithmic slope. State whether you fix primordial amplitude or present-day normalization.

## Before a data comparison
Record the matching scale, operator truncation, matter coupling, perturbation equations and priors. Identify a validity range for k and redshift. Name the data release, covariance and overlap with other samples before opening a likelihood.

An f(R) control tests the pipeline. Connecting it to the [PS calculation](lattice.md) requires a derived matching relation and uncertainty budget. Keep the [cosmology manuscript](https://github.com/joelbrownstein/quadratic-gravity/blob/main/sections/cosmology.tex) explicit about that gap.

## Reproduce this calculation
For an Einstein–de Sitter expansion and constant μeff, insert D = aⁿ. The growing solution obeys n² + n/2 − 3μeff/2 = 0. Compare its slope for two force laws.

Source · [§§8.5–8.7](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/cosmology.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import sqrt
for mu in (1,1.1):
    n = (-0.5 + sqrt(0.25 + 6*mu))/2
    print(mu, round(n,6))
PY
```
Expected output
```
1 1.0
1.1 1.058625
```
Validation · Matched the displayed output on Python 3.12.16. This solves for the growing eigenmode in each model. A finite-duration change in μeff would also require matching D and D′ at the boundaries.
Open question · At fixed initial amplitude and derivative, how large is the decaying component just after the force changes?
