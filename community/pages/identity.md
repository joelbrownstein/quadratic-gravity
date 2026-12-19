# The perfect square | Predict the fourth leg
Write X = Δσ and Y = (∂σ)². The local terms at four derivatives include
```
(Z₄/2) X² + g₃ X Y + g₄ Y²
= (Z₄/2) [X + (g₃/Z₄) Y]² + [g₄ − g₃²/(2Z₄)] Y².
```
For nonzero Z₄ the bare square therefore has 2Z₄g₄ − g₃² = 0. If your simulation code sets g₄ using g₃, measuring the input parameters merely repeats that choice.

## Design an independent test
- Fix the normalization using the inverse two-point function, allowing a p² term and checking different lattice orientations.
- Choose nonexceptional external momenta for the three-point function. Amputate and normalize against the cubic lattice vertex.
- Reserve a four-point geometry. Remove disconnected pieces and one-particle exchange in a consistent vertex convention. Use a matched prediction for the remaining projection.
- Perturb the bare quartic coefficient inside a stable region. Can the analysis distinguish the deformation?

The last two steps demand more than fitting the same local polynomial to all three measurements. Nonlocal momentum dependence and finite scheme conversions can contribute even when the divergent local terms preserve the square.

## What to read
[Holdom](https://arxiv.org/abs/2402.09223) motivates the family. [Anderson, Bateman, Herzog and Turok](https://arxiv.org/abs/2608.12210) give a perturbative preservation result. Identify the renormalization constants and Ward identity before specifying a lattice residual. Then compare [two regulators](tilt.md).

## Reproduce this calculation
Evaluate the local square residual at Z₄ = 1 and g₃ = 0.5, then shift only the quartic coupling.

Source · [Eq. (A.8)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/lattice_action.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for g4 in (0.125, 0.135):
    print(f'{2*1.0*g4-0.5**2:.3f}')
PY
```
Expected output
```
0.000
0.020
```
Validation · Matched the displayed output on Python 3.12.16. The injected deformation is detectable algebraically. An interacting vertex test must still account for scheme matching and exchange terms.
Open question · Can an independent four-point measurement distinguish a deformation this small?
