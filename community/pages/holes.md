# Black holes | What survived the horizon test?
Two candidate geometries have a regular Euclidean origin after identifying imaginary time. Only one has a proposed Lorentzian extension. What can we actually compare?

## A counterexample worth memorizing
For Schwarzschild outside the central singularity in geometric units, R = 0 and the Kretschmann invariant is 48 M²/r⁶. At r = 2M it is 3/(4M⁴). As r tends to zero it diverges. The trace alone misses the Weyl curvature, and a conformally flat PS ansatz cannot represent this geometry.

## Branch comparison
Read [Lü, Perkins, Pope and Stelle](https://arxiv.org/abs/1502.01028) alongside the [project reading list](https://github.com/joelbrownstein/quadratic-gravity/blob/main/BLACK_HOLE_READING_LIST.md). Choose a Schwarzschild and a non-Schwarzschild solution. Fix the action conventions, areal radius and normalization of time at infinity.
- At the horizon, tabulate near-horizon data and the period required by Euclidean regularity.
- At large radius, compare inferred mass and sensitivity to a growing mode. Repeat with higher integration precision.
- In the interior, ask which causal geodesics extend and whether freely falling tidal components stay bounded. Mark unavailable extensions explicitly.

A stability claim needs its own perturbation sector and boundary conditions. Move waveform questions to [the extraction clinic](wave.md).

## Reproduce this calculation
Evaluate the Kretschmann invariant at the horizon and half that areal radius, with G = c = 1.

Source · [Eq. (7.4)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for M in (1,2):
    K = lambda r: 48*M**2/r**6
    print(M, K(2*M), K(M)/K(2*M))
PY
```
Expected output
```
1 0.75 64.0
2 0.046875 64.0
```
Validation · Matched the displayed output on Python 3.12.16. Doubling M suppresses the horizon curvature invariant by 16. Halving r at fixed mass increases it by 64.
Open question · How would a proposed regular core change the small-radius scaling?
