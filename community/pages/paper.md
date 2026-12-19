# Research design | Does the square survive the cutoff?
The action in manuscript (4.1) ties three coefficients together. A lattice action can obey that relation exactly and still develop an effective two-derivative term. Which measurement would distinguish these effects? This is a proposed study. No interacting data are shown here.

## Start with the response
On the zero-mean lattice, reproduce (B.1) and test the force (A.7). Then compare the [tilt curvature](tilt.md) with low-momentum inverse two-point data. Vary the coefficient c₂ in (A.8) on stable ensembles. Repeat for a second stencil. A nonzero finite-box response alone does not determine a continuum counterterm.

## Test a prediction you did not impose
Use a nonzero three-point projection to define the coupling. Measure a separate four-point vertex, subtracting one-particle exchange. Match both to the same scheme. Check the prediction at a geometry that did not set the parameters. A bare algebraic identity does not predict every finite part of an off-shell vertex.

## When to double the box
Follow (B.2) after controlling the relevant term and resolving the expected change above the combined errors. A result confined to finite boxes should name those boxes. Unstable continuum fits remain inconclusive. Compare the [perturbative calculation](https://arxiv.org/abs/2608.12210) with the scheme actually used.

## Why other projects have their own seminars
[Ringdown](wave.md) requires tensor response. [Geometry and growth](matching.md) require an infrared model. [Learned sampling](sampling.md) becomes useful here if it reduces the cost of a validated scalar measurement.

## Reproduce this calculation
Illustrate sensitivity to a two-derivative term. For a fixed bare c₂ = 0.01 and Z₄ = 1, compare c₂h to h² on the lowest nonzero mode in lattice units.

Source · [Eq. (A.8)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/lattice_action.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import sin, pi
for n in (8,16,32,64):
    h = 4*sin(pi/n)**2
    print(n, round(0.01/h,4))
PY
```
Expected output
```
8 0.0171
16 0.0657
32 0.2602
64 1.0384
```
Validation · Matched the displayed output on Python 3.12.16. This is a free-kernel sensitivity check with a chosen coefficient. It does not measure a generated counterterm.
Open question · How should the matching condition change if this ratio grows during refinement?
