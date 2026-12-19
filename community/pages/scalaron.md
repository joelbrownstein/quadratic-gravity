# Starobinsky inflation | Where the scalar comes from
Begin with a Lorentzian metric theory, a reduced Planck mass Mₚ and a positive mass scale M. Suppress matter and Λ during the example.
```
S = (Mₚ²/2) ∫ √(−g) f(R) d⁴x
f(R) = R + R²/(6M²)
F = df/dR = 1 + R/(3M²)
```
In the conventions of manuscript (2.1), α = Mₚ²/(12M²). The coefficient fixes a physical mass scale because the Einstein term is present.

## From curvature to a potential
On the branch F > 0, set the Einstein-frame metric to F times the Jordan-frame metric and define φ = √(3/2) Mₚ log F. Use R = 3M²(F−1) in the Legendre transform.
```
V = Mₚ²(RF − f)/(2F²)
  = (3/4) Mₚ² M² [1 − exp(−√(2/3) φ/Mₚ)]²
```
At large positive φ the potential approaches a plateau. Expand at the origin and recover V ≈ M²φ²/2. That mass check catches a missing factor of two in the starting action.

## Why the distinction matters
The Euclidean scalar of manuscript §4 is obtained by restricting the metric before variation. This derivation started from the full metric f(R) model with an Einstein term. Matching a normalization between these constructions does not identify their quantum measures or physical states.

Read [Starobinsky’s original paper](https://doi.org/10.1016/0370-2693%2880%2990670-X) for the historical model, then [De Felice and Tsujikawa](https://arxiv.org/abs/1002.4928) for metric f(R) gravity. Continue to the [slow-roll calculation](inflation.md).

Compare the [first derivation](https://github.com/joelbrownstein/quadratic-gravity/blob/main/notes/SCALARON_BENCHMARK_DERIVATION.md) with the [matching roadmap](https://github.com/joelbrownstein/quadratic-gravity/blob/main/notes/SCALARON_PS_MATCHING_ROADMAP.md).

## Reproduce this calculation
Verify the scalar mass and the off-shell curvature-response identities. The script covers both the classical scalaron and the Gaussian comparison.

Source · [Eq. (7.7)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [SymPy benchmark](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/scripts/check_scalaron_benchmark.py) · [Derivation](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/notes/SCALARON_BENCHMARK_DERIVATION_CLAUDE.md) · [Eq. (8.3)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/cosmology.tex#L47-L60) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ and SymPy 1.14.0. The first two commands set up a local environment. Installation needs network access. Run from the folder containing main.tex in [the source ZIP](https://github.com/joelbrownstein/quadratic-gravity/archive/aa39aa6e865b92fb3e04544558a0e21237bf73bc.zip) or a checkout of that revision.
```
python3 -m venv .venv-qg
.venv-qg/bin/python -m pip install sympy==1.14.0
.venv-qg/bin/python scripts/check_scalaron_benchmark.py
```
Expected output
```
PASS  10c M->0_limit
PASS  11 euclid_aux_split
ALL PASS
```
Validation · Matched the displayed output on Python 3.12.16 with SymPy 1.14.0. These are the final lines of 31 passing symbolic checks. They verify algebra, including m₀² = Mₚ²/(12α), while the parent quantum measure remains an open problem.
Open question · Which term in the off-shell response would disappear if the contact term were omitted?
