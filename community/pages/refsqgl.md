# QGL | Computation and inference bibliography
Choose a statistic before choosing an algorithm. On a fixed budget, would a smaller error bar survive an independent rerun including training time?
[All reading paths](refsqg.md) · Record means a bibliographic starting point. Abstract and Text indicate checks reported in the linked project notes. Text can mean selected passages. Each question is a suggested exercise. A citation alone establishes no agreement.

## Sampling the lattice
Companion lesson · [When the fast chain is wrong](sampling.md)

Duane, Kennedy, Pendleton, Roweth (1987) · Hybrid Monte Carlo
Which step corrects finite integration error? Design a reversibility check that could fail even at high acceptance.
[Duane:1987](https://github.com/joelbrownstein/quadratic-gravity/blob/main/community/literature/references.bib#L1) · [DOI](https://doi.org/10.1016/0370-2693%2887%2991197-X) · Background reading · [Abstract](https://github.com/joelbrownstein/quadratic-gravity/blob/main/community/literature/BIB-01-Review.md#L20)

Lüscher, Weisz, Wolff (1991) · A numerical method to compute the running coupling in asymptotically free theories
At fixed input coupling, what must be retuned on a finer lattice before doubling the box? Compare the O(3) coupling with our three-point definition.
[LuscherWeiszWolff:1991](https://github.com/joelbrownstein/quadratic-gravity/blob/main/community/literature/references.bib#L11) · [DOI](https://doi.org/10.1016/0550-3213%2891%2990298-C) · Background reading · [Abstract](https://github.com/joelbrownstein/quadratic-gravity/blob/main/community/literature/BIB-01-Review.md#L21)

Wolff (2004) · Monte Carlo errors with less errors
For a derived coupling, plot the estimated variance against the autocorrelation window. Does the plateau agree with a block-size scan? Use the corrected equations.
[Wolff:2004](https://github.com/joelbrownstein/quadratic-gravity/blob/main/community/literature/references.bib#L21) · [DOI](https://doi.org/10.1016/S0010-4655%2803%2900467-3) · [arXiv](https://arxiv.org/abs/hep-lat/0306017) · [Erratum](https://doi.org/10.1016/j.cpc.2006.12.001) · Background reading · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/main/community/literature/BIB-01-Review.md#L22)

Albergo, Kanwar, Shanahan (2019) · Flow-based generative models for Markov chain Monte Carlo in lattice field theory
Check the corrected normalizations in arXiv v3, Eqs. (20) and (23), before deriving the independence acceptance ratio. How would you detect missing support?
[Albergo:2019](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L494) · [DOI](https://doi.org/10.1103/PhysRevD.100.034515) · [arXiv](https://arxiv.org/abs/1904.12072) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L14) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L12)

Del Debbio, Marsh Rossney, Wilson (2021) · Efficient Modelling of Trivializing Maps for Lattice φ⁴ Theory Using Normalizing Flows: A First Look at Scalability
Include training in the cost. How many independent configurations would repay it?
[DelDebbio:2021](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L500) · [DOI](https://doi.org/10.1103/PhysRevD.104.094507) · [arXiv](https://arxiv.org/abs/2105.12481) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L23) · [Abstract](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L13)

Ye et al. (2025) · ReplicationBench: Can AI Agents Replicate Astrophysics Research Papers?
Which files would a second group need to reproduce one point on our scaling plot?
[Ye:2025](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L546) · [arXiv](https://arxiv.org/abs/2510.24591) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L56) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L21)


## Inference and calibration
Companion lesson · [Does the square survive the cutoff?](paper.md)

Cranmer, Brehmer, Louppe (2020) · The frontier of simulation-based inference
Draw the simulator, latent variables, observations and learned quantities before proposing a network.
[Cranmer:2020](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L141) · [DOI](https://doi.org/10.1073/pnas.1912789117) · [arXiv](https://arxiv.org/abs/1911.01429) · Background reading · [Record](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/LITERATURE_MAP.md#L28)

Talts et al. (2018) · Validating Bayesian Inference Algorithms with Simulation-Based Calibration
Construct a prior-predictive rank test. Which failure could averaging across parameter space hide?
[Talts:2018](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L403) · [arXiv](https://arxiv.org/abs/1804.06788) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L31) · [Abstract](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/LITERATURE_MAP.md#L28)

Linhart, Gramfort, Rodrigues (2023) · L-C2ST: Local Diagnostics for Posterior Approximations in Simulation-Based Inference
Where in observation space would a local test be most informative after global calibration passes?
[Linhart:2023](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L517) · [DOI](https://doi.org/10.52202/075280-2460) · [arXiv](https://arxiv.org/abs/2306.03580) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L31) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L16)

Piras et al. (2024) · The future of cosmological likelihood-based inference: accelerated high-dimensional parameter estimation and model comparison
How would you separately validate a posterior contour and the evidence for a model?
[Piras:2024](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L522) · [DOI](https://doi.org/10.33232/001c.123368) · [arXiv](https://arxiv.org/abs/2405.12965) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L33) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L17)

Lee (2026) · Controlled Ensemble Null Tests of Dynamical Dark Energy Hints: Single-Probe Recovery of ΛCDM with BAO, Compressed-CMB, and SNe Mocks
In a mock generated at the null, how often does a fitted interval move away from the input?
[Lee:2026Null](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L528) · [DOI](https://doi.org/10.1140/epjc/s10052-026-16374-9) · [arXiv](https://arxiv.org/abs/2511.16703) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L33) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L18)


## Emulators as controlled approximations
Companion lesson · [Two universes with the same expansion](matching.md)

Piras, Spurio Mancini (2023) · CosmoPower-JAX: high-dimensional Bayesian inference with differentiable cosmological emulators
Which gradients would you compare with a finite-difference solver before sampling?
[PirasMancini:2023](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L397) · [DOI](https://doi.org/10.21105/astro.2305.06347) · [arXiv](https://arxiv.org/abs/2305.06347) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L27) · [Abstract](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/LITERATURE_MAP.md#L28)

Jense et al. (2025) · A complete framework for cosmological emulation and inference with CosmoPower
List the solver settings and parameter boundaries that must travel with a trained model.
[Jense:2024](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L506) · [DOI](https://doi.org/10.1093/rasti/rzaf002) · [arXiv](https://arxiv.org/abs/2405.07903) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L27) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L14)

Sáez-Casares, Rasera, Li (2023) · The e-MANTIS emulator: fast predictions of the non-linear matter power spectrum in f(R)CDM cosmology
Which reference spectrum enters the predicted boost? What happens outside the training family?
[SaezCasares:2023](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L511) · [DOI](https://doi.org/10.1093/mnras/stad3343) · [arXiv](https://arxiv.org/abs/2303.08899) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L27) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L15)

Rogers et al. (2019) · Bayesian emulator optimisation for cosmology: application to the Lyman-alpha forest
Where should the next expensive simulation be placed if the likelihood peak lies near an edge?
[Rogers:2019](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L534) · [DOI](https://doi.org/10.1088/1475-7516/2019/02/031) · [arXiv](https://arxiv.org/abs/1812.04631) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L37) · [Text](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L19)

Ho, Bird, Shelton (2022) · Multi-Fidelity Emulation for the Matter Power Spectrum using Gaussian Processes
Reserve a high-resolution run. How would you separate resolution bias from interpolation error?
[Ho:2022](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/references.bib#L540) · [DOI](https://doi.org/10.1093/mnras/stab3114) · [arXiv](https://arxiv.org/abs/2105.01081) · [First use](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/sections/ai_exploration.tex#L37) · [Abstract](https://github.com/joelbrownstein/quadratic-gravity/blob/aa39aa6e865b92fb3e04544558a0e21237bf73bc/AI_RESEARCH_MAP.md#L20)
