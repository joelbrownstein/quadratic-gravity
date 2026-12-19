# Perfect-square lab | Earn the first interacting point
The perfect-square (PS) scalar model gives us a tractable scalar calculation. Start by trying to break its free limit. A passing derivative check alone tells us little about the equilibrium distribution.

## Free-mode prediction
For a standard periodic nearest-neighbor Laplacian on N sites per direction, use a Fourier mode with integer components nᵢ. The squared operator has eigenvalue
```
λ(n) = [4/a² Σᵢ sin²(π nᵢ/N)]².
```
With a = 1, N = 4 and n = (1,0,0,0), expect 4. With n = (1,1,0,0), expect 16. The constant mode gives zero. Explain how the shift freedom is treated before inverting the kernel. Check the stencil against [the validation code](https://github.com/joelbrownstein/quadratic-gravity/blob/main/scripts/validate_scalar_regulator.py).

## Proposal for step scaling
Agree on a dimensionless observable u(L) and boundary conditions before sampling. Tune bare parameters to u(L) = u★, measure u(2L) at the same bare parameters and spacing, then repeat at finer a/L. Report tuning uncertainty and correlations. Vary the coarsest included spacing. A zero of the finite-spacing difference deserves scrutiny before a fixed-point interpretation.

Bring a table with L/a, target, achieved value, doubled-volume value, uncertainty and run ID. Leave unmeasured cells blank. See [sampling standards](sampling.md).

## Reproduce this calculation
Run the repository’s deterministic force, symmetry, free-mode and bound checks on a 4⁴ grid.

Source · [Eqs. (A.1)–(A.7)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/lattice_action.tex) · [Validation script](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/scripts/validate_scalar_regulator.py) · [Reference output](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/regulator-validation.json) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Run from the folder containing main.tex in [the source ZIP](https://github.com/joelbrownstein/quadratic-gravity/archive/aa39aa6e865b92fb3e04544558a0e21237bf73bc.zip) or a checkout of that revision.
```
python3 scripts/validate_scalar_regulator.py
```
Expected output
```
"status": "passed"
"directions_checked": 32
```
Validation · Matched the displayed output on Python 3.12.16. These are selected JSON fields. Require relative force error below 10⁻⁶, shift error below 10⁻¹² and free eigenvalue error below 10⁻¹⁰. Rounding can change the last digits. This run generates no interacting configurations.
Open question · Which additional check would expose a bias from the HMC integrator?
