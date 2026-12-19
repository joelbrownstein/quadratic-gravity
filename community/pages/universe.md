# Cosmology and the quantum universe
A theory of the universe needs both a rule for possible histories and an account of what observers measure within them. Pick either end of that problem.

## First encounter
Imagine two universes with identical expansion histories. Could a galaxy survey tell them apart? Exchange explanations with someone who began by asking what gives either history a probability.

## Read across the field
- Read [Feldbrugge, Lehners and Turok](https://arxiv.org/abs/1705.00192) alongside [Díaz Dorronsoro and collaborators](https://arxiv.org/abs/1705.05340). Compare contours and boundary data before debating the behavior of fluctuations.
- [Ishak](https://arxiv.org/abs/1806.10122) reviews cosmological tests of gravity. Find a measurement of distances and one of structure growth. List the assumptions that let an observer combine them.

## From class to research
Try the [two-saddle exercise](cosmos.md) or the [expansion and growth problem](matching.md). In manuscript §§8–9, identify the additional inputs needed to turn a comparison of phenomenological models into a prediction of quadratic gravity.

## Starobinsky inflation in three meetings
- [From R² to a scalar potential](scalaron.md) — derive the plateau and check its mass.
- [Two predictions from a plateau](inflation.md) — calculate the spectral tilt and tensor fraction.
- [What fixes the pivot?](reheating.md) — trace the expansion through reheating.

## Reproduce this calculation
Construct the Alcock–Paczyński ratio from two distances normalized by the same sound horizon. Use illustrative distances of 3,000 and 2,000 Mpc.

Source · [Eq. (8.6)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/cosmology.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
for rd in (140,150):
    ratio = (3000/rd)/(2000/rd)
    print(rd, round(ratio,4))
PY
```
Expected output
```
140 1.5
150 1.5
```
Validation · Matched the displayed output on Python 3.12.16. The common ruler cancels exactly here. Its cancellation cannot establish that the survey extraction is independent of gravitational assumptions.
Open question · Could growth distinguish two models with this same ratio?
