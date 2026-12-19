# Advanced lab | Tilt the field and measure the cost
Use the zero-mean periodic fluctuations of Appendix A. Impose an external slope v in direction 1 by adding v to every forward-oriented link difference along that direction, including boundary links. Oppositely oriented differences get −v. The periodic Laplacian of the fluctuations is unchanged. This defines an extra boundary-response experiment.

## A result to reproduce
Write D₁ for the centered first difference and V = N⁴. For (A.2), q(v) = q + 2v D₁s + v². If F = −log Z, differentiating twice gives
```
Υ = F″(0)/V = [⟨S″⟩ − Var(S′)]/V
S′ = 2λ₀² Σ q D₁s
S″ = λ₀² Σ [4(D₁s)² + 2q]
```
Prove that Σ(Δs)D₁s vanishes on the torus. For c₂ = 0 insert (B.1) to obtain the leading perturbative coefficient. With h = 4Σ sin²(kμ/2) and r = Σ sin²(kμ),
```
Υ = λ₀² K_N + O(λ₀⁴)
K_N = (1/V) Σ over k ≠ 0 of (r + 2h)/h²
```
The sum uses the symmetry of all four axes. At N = 8 the prediction is K₈ = 0.3631382652. Replacing half of q by the sum of squared centered differences changes the coefficient to 0.2679434099. These are finite mode sums. The calculation below enumerates the modes directly.

## A question for the group
Which part of a finite-volume response should a renormalization condition subtract? Try answering with independent nonzero-momentum data. Tuning the tilt to a target and then quoting agreement with that same target tests the tuning procedure alone. Return to [the research design](paper.md).

## Reproduce this calculation
Sum all 4,095 nonzero modes at N = 8 for the link stencil and the half-centered mixture. The second column gives K₈.

Source · [Eqs. (A.1)–(A.3)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/lattice_action.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from itertools import product
from math import sin, pi
n = 8
for t in (0,0.5):
    total = 0
    for k in product(range(n), repeat=4):
        if not any(k):
            continue
        h = 4*sum(sin(pi*i/n)**2 for i in k)
        r = sum(sin(2*pi*i/n)**2 for i in k)
        total += (r+2*((1-t)*h+t*r))/h**2
    print(t, round(total/n**4,10))
PY
```
Expected output
```
0 0.3631382652
0.5 0.2679434099
```
Validation · Matched the displayed output on Python 3.12.16. These finite sums reproduce the leading weak-coupling coefficients in this lesson. The twist and comparison stencil extend the linked action.
Open question · How much of the difference survives a common low-momentum matching condition?
