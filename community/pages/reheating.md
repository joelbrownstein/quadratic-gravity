# After inflation | What fixes the pivot?
An observer quotes a comoving scale k★ today. A theorist reports a prediction 55 e-folds before inflation ends. What assumptions connect those statements?

## Keep a ledger of expansion
At horizon exit use k★ = a★ H★ in natural units. Here end, reh and 0 denote the end of inflation, completion of reheating and today.
```
k★/(a₀ H₀) = exp(−N★) (aend/areh) (areh/a₀) (H★/H₀)
```
During a stage with constant effective equation of state w, conservation gives ρ proportional to a raised to −3(1+w). For fixed end density and lower reheating density, compare w = 0 with w = 1/3. Which stage lasts longer in e-folds? Identify where entropy conservation and thermal degrees of freedom enter the remaining factors.

## Answer check
For a given density ratio, the w = 0 stage takes more expansion. Use the same pivot when comparing the resulting [slow-roll predictions](inflation.md). Record the assumed decay channels before treating the allowed interval of N★ as a prediction.

## Open discussion
Selecting a background inflationary history still leaves the question of its quantum state. Compare [the no-boundary exercise](cosmos.md) with the choice of fluctuation state used in deriving the primordial spectrum.

## Reproduce this calculation
Let ρend/ρreh = 10¹². Compare the duration of two constant-w stages using the conservation law in this lesson.

Source · [§8.7, early-universe tests](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/cosmology.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from math import log
for w in (0,1/3):
    duration = log(1e12)/(3*(1+w))
    print(f'{w:.3f} {duration:.4f}')
PY
```
Expected output
```
0.000 9.2103
0.333 6.9078
```
Validation · Matched the displayed output on Python 3.12.16. The output gives e-folds of reheating under the stated idealizations. Converting this duration into N★ requires the rest of the expansion history.
Open question · How would a transition between the two equations of state affect N★?
