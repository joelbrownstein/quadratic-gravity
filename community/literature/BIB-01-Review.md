# BIB-01 review · Quadratic Gravity Commons
19 December 2026 · v9 evidence, v10 teaching edition

**Decision.** Add ten readings, enrich eleven records and flag one correction. Keep sixteen candidates for later review and omit one redundant survey from this edition. The resulting 86 readings cover 17 topics. The 75 existing manuscript citations are unchanged. The other eleven readings are background.

## Paper I · First establish what runs

Keep the conditional sign prediction in [observables.tex](../../sections/observables.tex#L14). For a single coupling with μ dλ/dμ = −b₀λ³, u = λ² and μ proportional to 1/L, doubling the box gives Δ(1/u) = −2b₀ ln 2 + O(u). This follows from the assumed beta function. A calculation of the proposed observable must establish that assumption.

**First calculation.** At fixed nonexceptional momentum integers, compute the amputated cubic projection and the two-point wavefunction factor together at one loop. Use the same zero-mode prescription, contact subtractions and tuning of the relevant p² term on both volumes. Separate cutoff terms from the finite matching term. Check for surviving IR scales and mixing with other couplings. At fixed μL, a scale-independent analytic change λFV = λ + cλ³ + … on a single tuned trajectory preserves b₀ by the chain rule. If those conditions fail, derive the additional terms before comparing slopes.

**First numerical check.** At fixed input u, extrapolate the inverse-coupling difference for paired volumes, then examine its small-u intercept. Compare the uncertainty from blocked samples to an autocorrelation-window analysis. Report the estimator, tuning uncertainty and fit stability. A flat result within large errors cannot distinguish the signs. Treat any acceleration from learned sampling as a separate comparison at matched precision including training cost.

**Citation priorities.** Attribute HMC and finite-size running first. Choose the error-analysis reference to match the estimator used. The two Buccio papers motivate the matching test, Romatschke motivates a contour caveat, and de Berredo-Peixoto and Shapiro motivate keeping the continued Euler term. No manuscript insertions were made.

## Added readings and evidence

Each link identifies the source checked by this review. Text indicates selected passages. The original Bond pass had record or abstract evidence only.

- **QGL · [Duane:1987](https://doi.org/10.1016/0370-2693%2887%2991197-X)** · Hybrid Monte Carlo. Publisher abstract. Use for HMC attribution at numerics.tex line 6. Check reversibility and the accept/reject step in the actual implementation.
- **QGL · [LuscherWeiszWolff:1991](https://doi.org/10.1016/0550-3213%2891%2990298-C)** · A numerical method to compute the running coupling in asymptotically free theories. Publisher abstract. Cite at the finite-size step in observables.tex lines 16–26. The O(3) example supplies a strategy. The proposed cubic normalization needs its own derivation.
- **QGL · [Wolff:2004](https://arxiv.org/pdf/hep-lat/0306017v4)** · Monte Carlo errors with less errors. PDF v4, autocorrelation analysis on p. 6 and correction to Eqs. (42) and (58). Read with the [2007 erratum](https://doi.org/10.1016/j.cpc.2006.12.001). Compare the Γ-method with the proposed block resampling in numerics.tex lines 8 and 31. Identify the estimator actually implemented before citing a method.
- **QGR · [BuccioParenteZanusso:2025](https://arxiv.org/pdf/2410.21475)** · Physical Running in Conformal Gravity and Higher Derivative Scalars. PDF §II A–C, Eqs. (1)–(3). The scalar action is quadratic in the scalar on a background metric. The resulting metric form factors illustrate how infrared logarithms can enter momentum running. They do not supply the perfect-square cubic vertex.
- **QGR · [BuccioDonoghuePercacci:2024](https://arxiv.org/pdf/2307.00055)** · Amplitudes and Renormalization Group Techniques: A Case Study. PDF Eq. (3) and the two- and four-point calculations. The shift-symmetric scalar has a quartic derivative interaction and is even under field reflection. A cubic coupling needs a different projection.
- **QGR · [Romatschke:2024](https://arxiv.org/pdf/2310.03815)** · Negative Coupling phi^4 on the Lattice. PDF Fig. 1 and accompanying contour discussion. [Proceedings record](https://inspirehep.net/literature/2709130), PoS LATTICE2023, 367. A complex contour is extra input. The perturbative map alone cannot identify two nonperturbative measures.
- **QGR · [BerredoPeixotoShapiro:2005](https://arxiv.org/pdf/hep-th/0412249)** · Higher Derivative Quantum Gravity with Gauss-Bonnet Term. PDF pp. 3–4. Compare the local variation in four dimensions with the continued counterterm basis at parent_theory.tex line 21. Translate curvature and coupling conventions before comparing coefficients.
- **QGB · [Lu:2015Spherical](https://arxiv.org/pdf/1508.00010)** · Spherically Symmetric Solutions in Higher-Derivative Gravity. Abstract. Read alongside [the shorter letter](https://arxiv.org/abs/1502.01028). Separate the classification of static families from their dynamical stability.
- **QGB · [Gannouji:2026](https://arxiv.org/pdf/2612.13401)** · Black-hole perturbations and stability in quadratic gravity. [Indexed abstract](https://inspirehep.net/literature/3239896), December preprint. Keep the odd-parity Schwarzschild calculation separate from the monopole. Require a text and boundary-condition check before using any numerical threshold.
- **QGC · [Whitt:1984](https://doi.org/10.1016/0370-2693%2884%2990332-0)** · Fourth-order gravity as general relativity plus matter. Publisher abstract. Use for the scalar representation of fourth-order gravity. Specify the invertible branch before deriving an inflationary potential.

## Changes to existing readings

Use the key to find the original manuscript record. The course displays the additions in metadata.json and the Albergo prompt in guide.txt. Stable keys retain their original year even when a journal year changes.

| Key | Evidence and action |
|---|---|
| Albergo:2019 | [1904.12072v3](https://arxiv.org/abs/1904.12072v3) · Check the normalization changes to Eqs. (20) and (23) before reusing the formula. |
| Wald:1993 | [10.1103/PhysRevD.48.R3427](https://doi.org/10.1103/PhysRevD.48.R3427) · Phys. Rev. D 48, R3427. |
| HoldomRen:2016 | [10.1142/S0218271816430045](https://doi.org/10.1142/S0218271816430045) · Int. J. Mod. Phys. D 25, 1643004. |
| BarkerGlavan:2026 | [10.1088/1475-7516/2026/05/052](https://doi.org/10.1088/1475-7516/2026/05/052) · JCAP 05 (2026) 052. Display 2026. |
| Holdom:2026NegativeMass | [10.1016/j.physletb.2026.140467](https://doi.org/10.1016/j.physletb.2026.140467) · Phys. Lett. B 877, 140467. |
| KawaiOhta:2025 | [10.1016/j.physletb.2025.139781](https://doi.org/10.1016/j.physletb.2025.139781) · Kawai and Ohta, Phys. Lett. B 868, 139781. |
| Linhart:2023 | [10.52202/075280-2460](https://doi.org/10.52202/075280-2460) · NeurIPS 36 proceedings. |
| Jense:2024 | [10.1093/rasti/rzaf002](https://doi.org/10.1093/rasti/rzaf002) · RASTI 4, rzaf002. Display 2025. |
| Liu:2026 | [2510.18733](https://arxiv.org/abs/2510.18733) · Associate the preprint with the existing journal record. |
| DESI:2025DR2 | [2503.14738](https://arxiv.org/abs/2503.14738) · Connect the DR2 BAO preprint to its journal record. |
| LVK:GWTC5 | [2605.27225](https://arxiv.org/abs/2605.27225) · Report number matches [LIGO-P2600152-v6](https://dcc.ligo.org/LIGO-P2600152/public). |
| LVK:GWTC5Tests | [2607.19293](https://arxiv.org/abs/2607.19293) · Report number matches [LIGO-P2500781-v17](https://dcc.ligo.org/LIGO-P2500781/public). |

The two GWTC matches establish work identity. Check the exact DCC revision separately when quoting a table or result.

## Held for discussion

Start the next seminar with 2612.29383. Have QGR identify the running scale and QGC identify the inflationary prediction that depends on it. For compact objects, compare 2612.10236 with 2612.13401 before generalizing a statement across parity sectors.

These candidates come from the returned search. Their presence here records a decision to defer, without endorsing their conclusions.

- QGR · [2112.01084](https://arxiv.org/abs/2112.01084) · Scale and Conformal Invariance in Higher Derivative Shift Symmetric Theories
- QGR · [hep-th/9706123](https://arxiv.org/abs/hep-th/9706123) · Renormalization group study of the higher derivative conformal scalar model
- QGR · [hep-th/0607128](https://arxiv.org/abs/hep-th/0607128) · Fixed Points of Higher Derivative Gravity
- QGR · [1403.4226](https://arxiv.org/abs/1403.4226) · Agravity
- QG · [gr-qc/9405057](https://arxiv.org/abs/gr-qc/9405057) · General relativity as an effective field theory: The leading quantum corrections
- QGR · [2612.29383](https://arxiv.org/abs/2612.29383) · From renormalization group flows to inflation in quadratic gravity
- QGR · [2610.40769](https://arxiv.org/abs/2610.40769) · The running of Weyl gauged gravity: asymptotic freedom, its obstruction, and a way out
- QGR · [2611.34097](https://arxiv.org/abs/2611.34097) · Higher derivatives and ghosts through three centuries
- QGR · [2602.21285](https://arxiv.org/abs/2602.21285) · Asymptotically (un)safe scattering amplitudes from scratch: a deep dive into the IR jungle
- QGR · [2605.29047](https://arxiv.org/abs/2605.29047) · Asymptotic Quantum Dynamics of Ghost Fields
- QGR · [2606.18349](https://arxiv.org/abs/2606.18349) · Ghosts versus Unstable Particles in Quantum Field Theory
- QGL · [2612.02695](https://arxiv.org/abs/2612.02695) · O(R^2) Contributions to Euclidean Correlation Functions in Quantum Gravity
- QGB · [2612.10236](https://arxiv.org/abs/2612.10236) · Polar quasinormal modes and quasibound states of black holes in quadratic gravity
- QGB · [2612.06577](https://arxiv.org/abs/2612.06577) · Exorcising ghosts with gravitational waves
- QGB · [2601.10806](https://arxiv.org/abs/2601.10806) · Shadow signatures and energy accumulation in Lorentzian-Euclidean black holes
- QGB · [2606.18128](https://arxiv.org/abs/2606.18128) · The free boundary problem in general relativity

**Omitted this round.** [Sotiriou and Faraoni](https://arxiv.org/abs/0805.1726) overlaps the existing De Felice–Tsujikawa review for the current exercise. Revisit it for a metric versus Palatini lesson.

## Audit trail

Claude reports v9 commit 1036f0e. The returned JSON matches the reconstructed v9 baseline `04a282afcbaf5f1f793d1cd1d955aa3091d3e1b7c51051c5811b6f5b9d0c5255`. Input BIB-01.json SHA-256 is `3b19c5c8461e662bb0620e0a2792bfcf38b102a60d4262641964567acc70acfd`.

The original checker returns exit 2 with 29 open items. It validates the structure and links of 46 logged queries and 39 paper decisions. Of 65 tasks, 38 were marked done, 18 partial and 9 pending. The two additional title flags are resolved above. All 13 older citation directions were reported checked by Claude. I did not rerun the Bond service. The reported index stopped on 17 December, leaving 18–19 December outside confirmed coverage. Search ranking and incomplete citation graphs preclude a claim of completeness.

Keep the returned files intact. Run the v9 checker against v9 for historical replay. The teaching changes produce a new baseline, so initialize a fresh [BIB-02 audit](BIB-02-Claude.md). Carry forward all 27 incomplete tasks, even where the underlying reading list changed.
