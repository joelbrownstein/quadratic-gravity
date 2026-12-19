# Inflation | Two predictions from a plateau
Use the [scalaron potential](scalaron.md). Let y = exp(√(2/3) φ/Mₚ) and let N count e-folds remaining until the end of inflation. Work at leading potential slow-roll order with a canonical Einstein-frame field.

## Derive the observables
```
εV = (Mₚ²/2)(V′/V)² = 4/[3(y−1)²]
ηV = Mₚ² V″/V = 4(2−y)/[3(y−1)²]
N ≈ (3/4) [y★ − yend − log(y★/yend)]
```
Use εV ≈ 1 to estimate yend = 1 + 2/√3. At large N, y★ ≈ 4N/3. Insert this into nₛ ≈ 1 − 6εV + 2ηV and r ≈ 16εV.
```
nₛ ≈ 1 − 2/N        r ≈ 12/N²
N = 50      nₛ ≈ 0.9600      r ≈ 0.00480
N = 55      nₛ ≈ 0.9636      r ≈ 0.00397
N = 60      nₛ ≈ 0.9667      r ≈ 0.00333
```
These illustrative estimates use the leading large-N approximation. Solve the implicit equation for y★ at N = 55 and compare. Which approximation made the largest difference?

## An observational question
Eliminate N to get r ≈ 3(1−nₛ)². Explain why another model with the same plateau shape could give the same leading relation. What additional data would distinguish the models?

Review the inflation discussion in [De Felice and Tsujikawa](https://arxiv.org/abs/1002.4928). Then ask [what fixes N](reheating.md).

## Reproduce this calculation
At N = 55, keep the logarithm in the slow-roll integral and solve by bisection. Compare the resulting nₛ and r with the leading large-N expressions.

Source · [Eq. (8.3), Λ = 0](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/cosmology.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import log, sqrt
N = 55
end = 1+2/sqrt(3)
lo, hi = end, 200
for _ in range(60):
    y = (lo+hi)/2
    if 0.75*(y-end-log(y/end)) < N:
        lo = y
    else:
        hi = y
eps = 4/(3*(y-1)**2)
eta = (2-y)*eps
print(f'{1-2/N:.6f} {12/N**2:.6f}')
print(f'{1-6*eps+2*eta:.6f} {16*eps:.6f}')
PY
```
Expected output
```
0.963636 0.003967
0.964977 0.003498
```
Validation · Matched the displayed output on Python 3.12.16. Both rows use slow roll. The second retains the implicit field relation and end point. This is a teaching extension of the metric action.
Open question · How large is the approximation error compared with moving the pivot by two e-folds?
