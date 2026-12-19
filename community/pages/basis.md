# Coupling dictionary | Translating curvature actions
In four Lorentzian dimensions use signature (−,+,+,+). Write the curvature-squared part of the bulk Lagrangian as αR² + βC². Here C is the Weyl tensor and E₄ is the Euler density. All contractions use the same metric.
```
E₄ = Riem² − 4 Ric² + R²
C² = E₄ + 2 Ric² − (2/3) R²
αR² + βC² = (α − 2β/3)R² + 2β Ric² + β E₄
```
If a paper uses aR² + b Ric², recover β = b/2 and α = a + b/3 for the local bulk equations, with the appropriate topological and boundary terms tracked separately.

## A sign worth checking
On the branch in manuscript (3.1), α = 1/(6f₀²) and β = −1/(2f₂²). Differentiate with respect to log μ, keeping the operator conventions fixed.
```
dα/d log μ = −(df₀/d log μ)/(3f₀³)
dβ/d log μ =  (df₂/d log μ)/f₂³
```
If both positive f couplings decrease, α increases and β becomes more negative. The sign of the slope of a coefficient alone does not tell you which coupling is asymptotically free.

## Three qualifications
- Compare the [Agravity conventions](https://arxiv.org/abs/1403.4226) with [Salvio’s review](https://arxiv.org/abs/1804.09944) before moving a coefficient between papers.
- The integrated Euler density with its boundary completion carries topological information in four dimensions. Check the dimension used in a regularized loop calculation before invoking the four-dimensional identity.
- The Euclidean αE in (4.3) needs its own definition. A positive simulation weight does not choose a Lorentzian vacuum. Read [Avramidi’s thesis](https://arxiv.org/abs/hep-th/9510140) with the background branch explicitly labeled.

Next compare a [subtraction scale with a physical momentum](running.md).

## Reproduce this calculation
Transform α = 2 and β = −3 into the Ricci basis and back. Track the Euler coefficient separately.

Source · [Eq. (2.2)](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/classical_gravity.tex) · [aa39aa6](https://github.com/joelbrownstein/quadratic-gravity/commit/aa39aa6e865b92fb3e04544558a0e21237bf73bc)
Requirements · Python 3.11+ with the standard library. Paste the entire block into Terminal from any folder.
```
python3 - <<'PY'
alpha, beta = 2., -3.
a, b = alpha-2*beta/3, 2*beta
print(a, b, beta)
print(a+b/3, b/2)
PY
```
Expected output
```
4.0 -6.0 -3.0
2.0 -3.0
```
Validation · Matched the displayed output on Python 3.12.16. The round trip recovers both bulk coefficients in four dimensions.
Open question · How would a comparison of on-shell actions with different topology retain the Euler term?
