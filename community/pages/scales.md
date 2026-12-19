# Scale check | Can a laboratory force reach a stellar black hole?
A useful first calculation is dimensional. Define x₂ = (GM/c²)/ℓ₂ with ℓ₂ = ℏ/(m₂c). For one solar mass the gravitational radius GM/c² is approximately 1.477 km.

## Conditional benchmark
[Lee and collaborators](https://arxiv.org/abs/2002.11761) report a 95% confidence limit of 38.6 μm on the range of a gravitational-strength Yukawa interaction in their experiment. Use this length for a scale comparison.
```
M = 10 solar masses     →     x₂ ≈ 14,770 m / 0.0000386 m ≈ 3.83 × 10⁸
x₂ = 0.5 at that range  →     M ≈ 1.31 × 10⁻⁸ solar masses
```
Where would a stellar ringdown model with x₂ near unity fall on that plot? What is the change if the horizontal axis is horizon radius instead of gravitational radius?

## Limits on the translation
Equation (2.3) of the manuscript has a scalar Yukawa term of relative strength +1/3 and a tensor term of −4/3. The experimental bound quoted for unit strength cannot simply be copied to that two-range force law. Refit the response for the sign, relative amplitudes, source geometry and possible cancellations. Then identify the assumptions connecting the weak-field pole to the strong-field mode.

A short range in a weak-field experiment does not decide what a high-curvature interior does. A proposed signal still needs a mechanism that reaches the exterior. Continue to [the extraction clinic](wave.md).

## Reproduce this calculation
Use the illustrative 38.6 μm range. Calculate x₂ for ten solar masses, then the mass in solar units giving x₂ = 0.5.

Source · [Eq. (7.11)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/black_holes.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
rg_sun = 1477
length = 38.6e-6
print(f'{10*rg_sun/length:.3e}')
print(f'{0.5*length/rg_sun:.3e}')
PY
```
Expected output
```
3.826e+08
1.307e-08
```
Validation · Matched the displayed output on Python 3.12.16. This is a conversion with an assumed range. A bound on two Yukawa terms requires the actual force model.
Open question · How would simultaneous scalar and tensor contributions change the inferred range?
