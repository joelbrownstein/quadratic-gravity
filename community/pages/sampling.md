# Methods clinic | When the fast chain is wrong
A learned proposal generates smooth configurations quickly and almost never visits a second region seen by a baseline chain. Which estimate would you trust? Start by checking whether both algorithms even target the same measure.

## Proposed blind comparison
- Freeze the action, volume, zero-mode prescription and observable before inspecting production traces. Reserve independent seeds for validation.
- On a small lattice compare with a known free covariance after projecting out the constant mode. For HMC record reversibility error, energy change and acceptance across step sizes.
- For an independent normalized proposal q and target π, test the correction below. Verify support wherever the target has mass. A state-dependent proposal requires conditional forward and reverse densities.
```
accept(x → y) = min(1, π(y) q(x) / [π(x) q(y)])
```
## What earns a speed claim?
Report effective samples per wall-clock hour for each observable, including the slowest one. Show training cost separately and amortized over the actual run. Compare dispersed starts, occupancy and autocorrelation windows. If estimates disagree beyond their joint uncertainty, publish the discrepancy first.

Attach code revision, random seeds, hardware, raw traces and analysis command. Read [the AI exploration design](https://github.com/joelbrownstein/quadratic-gravity/blob/main/sections/ai_exploration.tex) before proposing a benchmark.

## Reproduce this calculation
Test detailed balance for a two-state target with probabilities 0.8 and 0.2 and an independent proposal with probabilities 0.4 and 0.6.

Source · [Eq. (9.1)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
target, proposal = (0.8,0.2), (0.4,0.6)
for i,j in [(0,1),(1,0)]:
    flow = target[i]*proposal[j]
    accept = min(1,target[j]*proposal[i]/flow)
    print(i,j,round(accept,6),round(flow*accept,6))
PY
```
Expected output
```
0 1 0.166667 0.08
1 0 1 0.08
```
Validation · Matched the displayed output on Python 3.12.16. The stationary flows agree although acceptance differs. This finite-state check does not establish mixing on a scalar lattice.
Open question · What happens to the mixing time when the proposal almost never visits state 1?
