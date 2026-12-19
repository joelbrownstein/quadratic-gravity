# W4 clinic | From an auxiliary field to a detector
The [repository overview](https://github.com/joelbrownstein/quadratic-gravity) describes a finite-radius benchmark connecting a sharp front to a late-time waveform. The weak middle interval is an especially useful place to look for a numerical artifact.

## Proposed falsification test
Choose two reconstructions and define their overlap before plotting. Save the raw time coordinate, extraction radius, resolution, source normalization and subtraction convention. Align by the predicted front arrival and report any additional fitted shift separately.

Estimate a numerical floor from refinement differences and independent reconstruction residuals. Plot both beside the signed field. Mask ratios where the reference is consistent with zero. If a fitted frequency moves when the weak interval is excluded, publish both windows and their residuals.

## What would an observer measure?
Write the map from the auxiliary field to a metric perturbation. Specify the gauge and observer tetrad, then derive the tidal projection controlling relative acceleration. Recover a known limit and check extraction-radius dependence. A radiated-energy estimate also requires a flux definition and boundary conditions.

Bring one labeled figure with the words “auxiliary field”, “metric”, or “detector response” in the vertical-axis description. Invite a [theory reader](poles.md) to check mode conventions.

## Check the next calculation
The [time-bridge note](https://github.com/joelbrownstein/quadratic-gravity/blob/main/notes/WEYL_RINGDOWN_TIME_BRIDGE.md) follows the auxiliary field. The repository also contains metric and curvature outputs. Try the [observer exercise](observer.md) to see how the choice of output affects the peak time.

## Reproduce this calculation
Recompute the maximum absolute disagreement in each overlap window from the two reconstructions. The front uses v and the late overlap uses t.

Source · [§7.7](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [Front CSV](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/notes/validation/w4_bridge_front_overlap.csv) · [Late CSV](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/notes/validation/w4_bridge_late_overlap.csv) · [Tolerances](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/notes/validation/w4_bridge_validation.json) · [Validation code](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/scripts/weyl_ringdown/validate_w4_bridge.py) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Run from the folder containing main.tex in [the source ZIP](https://github.com/joelbrownstein/quadratic-gravity/archive/aa39aa6e865b92fb3e04544558a0e21237bf73bc.zip) or a checkout of that revision.
```
python3 - <<'PY'
import csv
for window in ('front','late'):
    path = 'notes/validation/w4_bridge_'+window+'_overlap.csv'
    with open(path, newline='') as f:
        rows = list(csv.DictReader(f))
    error = max(abs(float(r['K_bridge']) -
                    float(r['K_previous_'+window])) for r in rows)
    print(window, len(rows), f'{error:.5e}')
PY
```
Expected output
```
front 101 7.95267e-11
late 1505 4.95647e-15
```
Validation · Matched the displayed output on Python 3.12.16. These maxima agree with the W4 bridge record. The front has a peak-relative criterion and the late interval has an absolute criterion. This checks stored K values only.
Open question · Would either discrepancy materially change the fit if you shifted the start of the fitting window?
