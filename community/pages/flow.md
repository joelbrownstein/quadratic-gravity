# Step scaling | From a beta function to two boxes
Assume a weakly coupled scalar has μ dλ/dμ = −b₀λ³ + higher orders with b₀ positive. Define u = λ² in one specified scheme. At leading order the reciprocal has constant slope.
```
d(1/u)/d log μ = 2 b₀
μ = c/L
1/u(2L) − 1/u(L) = −2 b₀ log 2
```
The coupling grows as the box gets larger. This sign test is easy to reverse if one graph uses μ and the other L.

## A numerical thought experiment
Set b₀ = 0.1 and u(L) = 0.2 purely for practice. The leading change in u is 2 b₀ u² log 2 ≈ 0.00555. Suppose each estimate has independent standard error 0.006. The error of the difference is about 0.00849. A negative estimate would be unsurprising. How does covariance change the conclusion?

## A scale from a dimensionless coupling
Integrating the same equation gives Λ = μ exp[−1/(2 b₀u(μ))] at one loop. Verify that its derivative vanishes at this order. The inferred scale changes under a finite redefinition of u. Identifying it with a mass measured in nature requires additional matching.

## Bring this to the laboratory
Specify momenta, boundary conditions and the condition for the relevant operator. Keep the bare action fixed inside each L and 2L pair. Retune between resolutions. [Cheng and collaborators](https://arxiv.org/abs/1404.0984) offer a gauge-theory example of cutoff sensitivity. For this scalar, start with the [independent vertex test](identity.md).

## Reproduce this calculation
Compare the leading step with the uncertainty of two independent estimates, each with standard error 0.006.

Source · [Eq. (B.2)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/observables.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import log, sqrt
u, b0 = 0.2, 0.1
delta = 2*b0*u*u*log(2)
error = sqrt(2)*0.006
print(f'{delta:.6f} {error:.6f} {delta/error:.3f}')
PY
```
Expected output
```
0.005545 0.008485 0.654
```
Validation · Matched the displayed output on Python 3.12.16. This hypothetical change is smaller than one standard error. The input b₀ is an exercise value.
Open question · What precision would be needed to resolve this change at three standard errors?
