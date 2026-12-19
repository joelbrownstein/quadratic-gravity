# Effective theories | What can a truncated action tell us?
Consider the Euclidean toy inverse propagator p²(1 + p²/M²). Two readers receive this expression. One treats it as exact. The other knows it only through order p⁴. They need different information to interpret its extra pole.
```
1/[p²(1+p²/M²)] = 1/p² − 1/(p²+M²)
                   = 1/p² − 1/M² + p²/M⁴ + …
```
The expansion works for |p²| below M². Add c p⁶/M⁴ to the inverse propagator. The known coefficients through p⁴ stay fixed while the roots near the cutoff can move.

## Why keep the question open?
An effective theory has a stated domain of validity. A proposed fundamental four-derivative theory makes a stronger commitment about its propagating degrees of freedom. If an additional pole lies well inside a claimed domain, its residue and state prescription require an explanation. Simply calling a theory effective does not resolve that problem.

## Where to go next
Read [Donoghue on low-energy gravity](https://arxiv.org/abs/gr-qc/9405057) alongside [Salvio on quadratic gravity](https://arxiv.org/abs/1804.09944). The optional [ghost and state seminar](poles.md) pursues the issue further. For an observational example, try the [black-hole scale check](scales.md).

## Reproduce this calculation
For x = p²/M², compare 1/(1+x) with its approximation 1−x. Print the relative error at three momenta.

Source · [§3.1](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/parent_theory.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for x in (0.01,0.1,1):
    exact = 1/(1+x)
    print(f'{x:g} {abs((1-x)/exact-1):.4f}')
PY
```
Expected output
```
0.01 0.0001
0.1 0.0100
1 1.0000
```
Validation · Matched the displayed output on Python 3.12.16. The error equals x². The expansion loses accuracy at the scale used to define x.
Open question · How far below M does this truncation give a relative error below one percent?
