# Blackboard 01 | A finite potential with divergent tides?
In a familiar four-dimensional linearized, static, point-source example, take positive inverse lengths m₂ and m₀ and units c = 1. Use the following expression as a given. It includes the two massive sectors.
```
Φ(r) = −GM [1 − (4/3) exp(−m₂ r) + (1/3) exp(−m₀ r)] / r
```
Before expanding, predict which cancellation survives if the scalar decouples. Does taking m₀ to infinity commute with the short-distance expansion?

## Blackboard check
The constant in the bracket is zero. Expanding through quadratic order gives
```
Φ(r) = −GM [(4m₂ − m₀)/3 + (m₀² − 4m₂²) r/6 + O(r²)].
```
At fixed positive r, removing the scalar first leaves a bracket approaching −1/3 as r approaches zero. The finite-mass expansion requires both products mᵢr to be small. It gives no uniform large-mass approximation.

For a radial function the two tangential Hessian eigenvalues are Φ′/r. Unless m₀ = 2m₂, these diverge even though Φ is finite. At the tuned ratio this particular divergence cancels. Neither case establishes geodesic completeness. Which metric components would you reconstruct, and where is linearization credible?

## A 45-minute meeting
Give the expansion ten minutes, the Hessian ten, and a challenge to the point-source assumption fifteen. Use the last ten to design a finite-source control at fixed total mass. Leave the proposed order of limits on the board.

Reading · [Salvio, Quadratic Gravity](https://arxiv.org/abs/1804.09944). Continue with [black-hole diagnostics](holes.md).

## Reproduce this calculation
Set GM = m₂ = 1. Compare the constant and linear terms of the potential for two scalar masses.

Source · [Eq. (2.3)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/classical_gravity.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for m0 in (1, 2):
    constant = -(4-m0)/3
    slope = (4-m0**2)/6
    print(m0, constant, slope)
PY
```
Expected output
```
1 -1.0 0.5
2 -0.6666666666666666 0.0
```
Validation · Matched the displayed output on Python 3.12.16. The second row cancels the linear term. This checks a short-distance series in the linearized model.
Open question · Does a source of finite radius remove the same tidal divergence without tuning the mass ratio?
