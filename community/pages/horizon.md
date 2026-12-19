# Euclidean gravity | A black hole as a thermometer
In units G = c = ℏ = kB = 1, write the Euclidean Schwarzschild metric with f = 1 − rₕ/r and rₕ = 2M. Consider only the time and radius plane very near the horizon.
```
ρ² = 4rₕ(r − rₕ)
ds² ≈ dρ² + ρ² [dτ/(2rₕ)]²
```
For a smooth origin, τ/(2rₕ) must be an angle of period 2π. Hence the inverse temperature is 4πrₕ and T = 1/(8πM). A heavier black hole is colder. Differentiate M with respect to T and discuss canonical stability in asymptotically flat space.

## Change the action
The Euclidean section ends at rₕ. What has this calculation taught us about r = 0? Consider a different theory with the same metric as a stationary solution. The period follows from the local geometry. Entropy can depend on how the Lagrangian varies with curvature.

## Reading
Use [Gibbons and Hawking](https://doi.org/10.1103/PhysRevD.15.2752) for the action approach and [Wald](https://arxiv.org/abs/gr-qc/9307038) for the Noether charge. Write down the assumed boundary data and horizon symmetries. Continue to [the stability question](branches.md).

## Reproduce this calculation
Compare the inverse temperature and heat capacity at two masses in natural units.

Source · [Eqs. (7.1)–(7.3)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import pi
for M in (1,2):
    period = 8*pi*M
    T = 1/period
    C = -8*pi*M*M
    print(f'{M} {period:.4f} {T:.6f} {C:.4f}')
PY
```
Expected output
```
1 25.1327 0.039789 -25.1327
2 50.2655 0.019894 -100.5310
```
Validation · Matched the displayed output on Python 3.12.16. The inferred temperature halves and dM/dT stays negative for this asymptotically flat family.
Open question · What changes if the temperature is measured at the wall of a finite cavity?
