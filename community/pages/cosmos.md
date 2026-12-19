# Cosmology | What did the saddle select?
A regular Euclidean solution and a probability distribution over classical histories are different stages of an argument. Reconstruct the steps between them before comparing any cosmological parameters.

## A two-saddle exercise
Take two semiclassical contributions with complex actions I₁ and I₂ and prefactors A₁ and A₂ in units ℏ = 1. For decohered alternatives with a common measure and no extra conditioning, compare the diagonal weights.
```
w₁/w₂ ≈ |A₁/A₂|² exp[−2 Re(I₁ − I₂)]
```
For equal real parts and a prefactor ratio of two, the ratio is four. Now let the alternatives interfere. Expand the squared modulus of the sum. Which phase disappeared in the diagonal approximation?

## Questions for a reading meeting
Specify the contour, boundary data and criterion for a classical history. State how the perturbation state is chosen. For an arrow of time, identify the coarse graining and follow a perturbation through any proposed turning surface. Reversing a coordinate by itself supplies no entropy calculation.

Use [the Hartle reading list](https://github.com/joelbrownstein/quadratic-gravity/blob/main/HARTLE_COSMOLOGY_READING_LIST.md). Send one assumption that could change the ordering of histories to [the matching group](matching.md).

## Reproduce this calculation
Give two saddle amplitudes magnitudes 2 and 1. Compare their diagonal weight ratio with the coherent squared sum at three relative phases.

Source · [Eq. (8.1)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/cosmology.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
from cmath import exp
from math import pi
for phase in (0,pi/2,pi):
    a,b = 2,exp(1j*phase)
    print(round(abs(a/b)**2,5), round(abs(a+b)**2,5))
PY
```
Expected output
```
4.0 9.0
4.0 5.0
4.0 1.0
```
Validation · Matched the displayed output on Python 3.12.16. The first column is a ratio. The second is an unnormalized intensity. Its interference term vanishes at π/2 in this example.
Open question · Which observables or coarse graining would justify neglecting interference in a cosmological calculation?
