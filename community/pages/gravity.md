# Gravitation and compact objects
General relativity lets you ask three distinct questions about a black hole. Which geometries satisfy the equations? Which persist under a disturbance? Which produce a signal that reaches a particular observer?

## First encounter
A freely falling observer carries a small sphere of test particles. Describe its deformation outside a Schwarzschild black hole. Why can a cloud stretch and squeeze even when the Ricci tensor vanishes? Use the answer to distinguish tidal curvature from a change of local volume.

## Read across the field
- [Lü, Perkins, Pope and Stelle](https://arxiv.org/abs/1502.01028) exhibit a second black-hole branch in higher-derivative gravity. List the boundary conditions before comparing masses.
- [Berti, Cardoso and Starinets](https://arxiv.org/abs/0905.2975) introduce quasinormal modes. Distinguish the frequency of a mode from the amplitude excited by a source.
- [Liu, Quintin and Afshordi](https://arxiv.org/abs/2411.19311) explore complex cores. Ask whether conformal symmetry of the equations implies that the Weyl tensor of their solution vanishes.

## From class to research
Try the [curvature counterexample](holes.md), then visit the [waveform extraction clinic](wave.md). In manuscript §7, mark each step that requires restoring degrees of freedom absent from a conformally flat scalar model.

## Three more blackboards
- [A black hole as a thermometer](horizon.md) — reconstruct the period from smoothness.
- [Three meanings of instability](branches.md) — compare linear modes with a nonlinear endpoint.
- [A laboratory force and a stellar black hole](scales.md) — check the units behind a proposed observation.

## Reproduce this calculation
Use radial and transverse relative-acceleration eigenvalues in Schwarzschild, with GM = 1 and r = 4. Compare their trace with the curvature invariant.

Source · [Eq. (7.4)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
r = 4
tides = [x/r**3 for x in (2,-1,-1)]
print(sum(tides), 8*sum(x*x for x in tides), 48/r**6)
PY
```
Expected output
```
0.0 0.01171875 0.01171875
```
Validation · Matched the displayed output on Python 3.12.16. The trace vanishes in vacuum. In this purely electric example the quadratic contraction retains the tidal information.
Open question · Would the same shortcut recover the curvature invariant with a nonzero magnetic Weyl component?
