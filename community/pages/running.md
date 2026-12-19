# Renormalization | Which scale moved?
A subtraction scale μ, a momentum transfer Q and a lattice size L can all label a curve. Identifying their slopes is a physical claim. Our first theory meeting asks what evidence would justify it.

## Two logarithms on one board
```
A(Q) = g(μ) + a log(Q²/μ²) + b log(m²/μ²)
```
Use this schematic dimensionless amplitude with fixed m and one-loop coefficients held constant to this order. Requiring μ independence gives d g/d log μ = 2(a+b). Varying Q at fixed μ gives 2a. Setting μ = Q after differentiating should leave the physical slope unchanged. Show explicitly where the b term goes.

## Reading pair
Start with [Salvio’s review](https://arxiv.org/abs/1804.09944) for the action and particle content. Then reconstruct the argument in [Physical running of couplings in quadratic gravity](https://arxiv.org/abs/2403.02397). Treat its identification of physical running as an argument to examine. The exercise above is algebra, not a calculation of gravitational beta functions.

## First contribution
Take one coefficient from [the parent theory section](https://github.com/joelbrownstein/quadratic-gravity/blob/main/sections/parent_theory.tex). Record the operator basis, action normalization, signature, external states and held-fixed quantities. Ask another reader to reproduce the sign after changing variables from g to 1/g². Compare with [Kawai and Ohta](https://arxiv.org/abs/2505.16578) and then with [finite-volume running](lattice.md).

## Reproduce this calculation
Use the two-log model with a = 0.03, b = 0.02 and m = 3. Compare varying μ at fixed Q with changing Q at fixed μ.

Source · [§3.2](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/parent_theory.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import log
def amplitude(Q, mu):
    g = 1 + 0.10*log(mu)
    return g + 0.03*log((Q/mu)**2) + 0.02*log((3/mu)**2)
for Q, mu in [(1,1), (1,2), (2,2)]:
    print(Q, mu, round(amplitude(Q,mu),6))
PY
```
Expected output
```
1 1 1.043944
1 2 1.043944
2 2 1.085533
```
Validation · Matched the displayed output on Python 3.12.16. The first two values agree by construction. Only the external momentum changes in the last step. These coefficients are illustrative.
Open question · Which term would be misidentified if all scale dependence were attributed to g alone?
