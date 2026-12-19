# Observer lab | When did the signal peak?
Two researchers analyzing the same infall claim different times for the largest signal. Before asking about numerical error, ask which column each one plotted.

## Set the experiment
Use the [stored waveform](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6/notes/validation/w4_metric_waveform.csv) for a sourced monopole with GM = 1, μ = 0.5 and extraction radius 200. The [metric code](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6/scripts/weyl_ringdown/w4_metric.py) specifies the normalization, areal-radius comparison and observer velocity relative to the Kodama frame. The time t is a coordinate time.

## Interpret the difference
The massive radial and transverse extrema below occur 53 time units apart. What would go wrong if you interpreted that separation as a propagation delay? The components are sampled at the same radius. They project different aspects of the field. Compare the baseline before fitting a peak or interpreting a phase.

The [validation record](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6/notes/validation/w4_metric_validation.json) records successful checks and explicitly leaves full W4 incomplete. A sampled extremum of a finite-radius curvature component does not supply detector strain or radiated energy. Identify the extra calculation required for each.

## Reproduce this calculation
Find the sampled time and signed value at the largest absolute excursion of four columns. Keep the total and massive-only responses separate.

Source · [§7.7](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [Waveform CSV](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/notes/validation/w4_metric_waveform.csv) · [Metric code](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/scripts/weyl_ringdown/w4_metric.py) · [Validation record](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/notes/validation/w4_metric_validation.json) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Run from the folder containing main.tex in [the source ZIP](https://github.com/joelbrownstein/quadratic-gravity/archive/aa39aa6e865b92fb3e04544558a0e21237bf73bc.zip) or a checkout of that revision.
```
python3 - <<'PY'
import csv
with open('notes/validation/w4_metric_waveform.csv',newline='') as f:
    rows = list(csv.DictReader(f))
print(len(rows), 'samples')
for key in ('K','tidal_radial_q','tidal_transverse_q','tidal_transverse_total'):
    row = max(rows, key=lambda item: abs(float(item[key])))
    print(key, int(float(row['t'])), f'{float(row[key]):+.5e}')
PY
```
Expected output
```
901 samples
K 574 +2.85775e-08
tidal_radial_q 574 -1.42865e-08
tidal_transverse_q 521 -8.22706e-09
tidal_transverse_total 492 +7.07241e-08
```
Validation · Matched the displayed output on Python 3.12.16. This checks sampled extrema of the supplied waveform without interpolation. The solver and flux extraction are outside this check.
Open question · How stable is the inferred time offset if the sampling interval changes?
