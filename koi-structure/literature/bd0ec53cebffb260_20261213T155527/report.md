# How is tunable coupling implemented in superconducting processor architectures with fixed-frequency qubits, and how do the authors justify their choice of coupling scheme?

Query hash bd0ec53cebffb260 · 2026-12-13 · 4 workers · 50 papers · Related Work review 93/100

[Read the synthesis](#related-work). Direct evidence addresses switchable interqubit coupling with hardware-fixed data qubits. Adjacent papers cover related hardware or gate architectures. Background papers supply context.

For 7 papers the evidence is limited to abstracts. The per-paper entries link to the source used.

## Clusters

### Flux-controlled double-transmon couplers

Two auxiliary transmons share a flux-threaded loop with an additional Josephson junction. The studies target fast entanglement and low residual ZZ for fabrication-fixed, highly detuned data transmons.

#### Double-Transmon Coupler: Fast Two-Qubit Gate with No Residual Coupling for Highly Detuned Superconducting Qubits

2022 · Hayato Goto · [Paper](https://doi.org/10.1103/physrevapplied.18.034038)

**TLDR.** An additional junction connects the two coupler transmons. An adiabatic flux excursion raises and lowers ZZ, yielding a simulated 24 ns CZ with average fidelity above 99.99% for 0.7 GHz data-qubit detuning. The dressed qubit frequencies shift slightly with coupler flux.

**Ответ на вопрос.** Goto proposes biasing a common Josephson-junction loop joining two coupler transmons at a zero of idle ZZ and pulsing its flux to generate CZ between fixed-frequency data transmons. He motivates the double-transmon coupler by the difficulty of canceling residual ZZ with the conventional single-transmon coupler outside the straddling regime and by the value of large detuning for reducing frequency crowding and crosstalk.

**Цитаты.**

> adiabatically increased and then decreased by controlling the external flux
>
> — Identifies how CZ is activated. [Section IV, Fig. 3 discussion](https://arxiv.org/pdf/2203.11451)

> highly detuned fixed-frequency transmons
>
> — Establishes the data-qubit regime. [Abstract](https://arxiv.org/pdf/2203.11451)

#### High-performance multiqubit system with double-transmon couplers: Toward scalable superconducting quantum computers

2024 · Kentaro Kubo, Yinghao Ho, Hayato Goto · [Paper](https://doi.org/10.1103/physrevapplied.22.024057)

**TLDR.** Alternate qubit frequency bands and optimize the coupler flux biases and gate pulses. The decoherence-free circuit simulations give residual ZZ and ZZZ on the order of 1 kHz or less in the three-qubit idle system and average fidelities above 99.99% for 30 ns CZ gates. The authors attribute part of the advantage over their comparator to smaller stray coupling between next-nearest neighbors.

**Ответ на вопрос.** Kubo, Ho and Goto model three hardware-fixed transmons linked by two double-transmon couplers, each formed from two fixed-frequency transmons connected through a shared flux loop with an additional Josephson junction. They pulse the active coupler loop to turn on longitudinal coupling for CZ and keep the other coupler at its idle bias. They explicitly choose this design because it suppresses residual coupling even for strongly detuned neighbors, where their single-transmon coupler comparator performs worse, while allowing detuning that reduces microwave crosstalk.

**Цитаты.**

> three fixed-frequency qubits coupled via two double-transmon couplers
>
> — Establishes the hardware and topology modeled. [Abstract](https://arxiv.org/html/2402.05361)

> optimized flux pulse
>
> — Specifies the active coupler control for CZ. [Section III.2.1, CZ-gate paragraph](https://arxiv.org/html/2402.05361)

#### Realization of High-Fidelity CZ Gate Based on a Double-Transmon Coupler

2024 · Rui Li et al. · [Paper](https://doi.org/10.1103/physrevx.14.041050)

**TLDR.** The two coupler modes mediate flux-dependent ZZ. At idle the measured residual ZZ divided by 2π was −6.3 kHz. A 48 ns reinforcement-learning-optimized coupler pulse and local virtual Z corrections for shifts in the dressed qubit frequencies yielded a CZ fidelity of 99.90 ± 0.01% by Clifford interleaved randomized benchmarking over 12 h.

**Ответ на вопрос.** Li et al. implement a double-transmon coupler between single-junction fixed-frequency data transmons detuned by 464 MHz. They tune the flux through the shared three-junction coupler loop to minimize idle ZZ and pulse it for CZ. They choose this scheme to combine low idle ZZ and a fast entangling gate at large detuning, where frequency crowding is easier to manage.

**Цитаты.**

> qubits contains only a single Josephson junction
>
> — Establishes the data-qubit hardware configuration. [Section IV, CZ pulse discussion](https://journals.aps.org/prx/pdf/10.1103/PhysRevX.14.041050)

> minimum residual ZZ interaction
>
> — Identifies the measured idle behavior. [Section I](https://journals.aps.org/prx/pdf/10.1103/PhysRevX.14.041050)

### Flux-controlled single-mode couplers and their calibration

A tunable auxiliary transmon changes the mediated interaction and the multilevel spectrum. The papers study the resulting ZZ landscape, gate pulses, flux-line correction, or routing through waveguides. Data-qubit hardware varies across the papers.

#### High-fidelity two-qubit gates with transmon qubits using bipolar flux pulses and tunable couplers

2025 · Nikita S. Smirnov et al. · [Paper](https://arxiv.org/abs/2509.04965)

**TLDR.** Unipolar coupler pulses enable exchange during the two strong qubit lobes, with a weak intermediate qubit pulse setting the phase while coupling is off. Interleaved cross-entropy benchmarking gives 99.48 ± 0.09% fidelity to a best-fit 160° CPhase on the two-qubit cell, with idle |ZZ|/2π below 5 kHz. Table 3 separately surveys hardware-fixed qubit architectures with coupler-only flux control, including single- and double-transmon couplers.

**Ответ на вопрос.** Both data transmons are SQUID-tunable: Q1 is actively flux-pulsed during the gate and Q2 is held at its bias, so the authors’ device is outside the hardware-fixed pair scope. A grounded, capacitively connected SQUID-transmon coupler changes the mediated XY coupling strength, which offsets direct exchange at idle. The authors chose tunable coupling to suppress idle ZZ at small qubit detuning, engineered the spectrum to reduce coupler leakage, and chose bipolar qubit pulsing for echo-like noise protection, pulse repeatability and straightforward phase calibration.

**Цитаты.**

> parked at a constant frequency
>
> — Q2 is held at bias during operation, although it has flux-tunable hardware. [Section II.1, first device description](https://arxiv.org/html/2509.04965)

> suppression of residual ZZ interactions at small qubit detunings
>
> — States the authors’ rationale for the coupling architecture. [Section III, opening paragraph](https://arxiv.org/html/2509.04965)

#### High-precision pulse calibration of tunable couplers for high-fidelity two-qubit gates in superconducting quantum processors

2024 · Tian-Ming Li et al. · [Paper](https://arxiv.org/abs/2410.15041)

**TLDR.** Measure the coupler flux step response through a nearby qubit and predistort the waveform. The reported average XEB fidelities are 99.37 ± 0.04% for adiabatic CZ, 99.61 ± 0.04% for diabatic CZ and 99.82 ± 0.02% for diabatic iSWAP.

**Ответ на вопрос.** On the flip-chip processor, adiabatic CZ uses a fast pulse on the SQUID coupler alone to activate ZZ while the flux-tunable qubits are held at their biases. Diabatic CZ also pulses the higher-frequency qubit. The authors use qubit–coupler hybridization to detect coupler pulse distortion with the existing qubit excitation and readout hardware.

**Цитаты.**

> only the coupler is biased via the fast Z pulse
>
> — Specifies the control used for adiabatic CZ. [Section IV, Fig. 3a discussion](https://arxiv.org/html/2410.15041v1)

> without exciting the coupler
>
> — Identifies one of the calibration advantages claimed by the authors. [Section V](https://arxiv.org/html/2410.15041v1)

#### Long-distance transmon coupler with CZ gate fidelity above $99.8\%$

2022 · Fabian Marxer et al. · [Paper](https://arxiv.org/abs/2208.09460)

**TLDR.** The extenders mediate direct qubit–qubit and qubit–coupler capacitive paths. Operating the coupler below the data-qubit frequencies allows a low-ZZ idle point and a pulse toward its sweet spot without crossing readout modes. The diabatic 33 ns CZ achieved 99.81 ± 0.02% average fidelity by interleaved randomized benchmarking at 1.96 mm spacing.

**Ответ на вопрос.** Both data transmons are flux-tunable hardware held at chosen DC biases during the gate, with fast flux applied only to the floating transmon coupler. The authors chose two waveguide extenders to maintain useful coupling across millimeter-scale spacings, free space for individual readout resonators and Purcell filters, and reduce simulated non-neighbor coupling and control-line crosstalk.

**Цитаты.**

> Both qubits used in the experiment are flux-tunable transmon qubits
>
> — Establishes the hardware scope. [Appendix D](https://arxiv.org/html/2208.09460)

> two waveguide extenders
>
> — Identifies the geometric design choice. [Section I](https://arxiv.org/html/2208.09460)

#### Optimizing frequency allocation for superconducting quantum processors with frequency-tunable qubits

2024 · Bi-Ying Wang et al. · [Paper](https://doi.org/10.1007/s11433-024-2527-3)

**TLDR.** An open-loop numerical procedure selects weights for a frequency-allocation objective. The approximately 99.9% result on the nine-qubit chip is measured single-qubit fidelity.

**Ответ на вопрос.** The hardware combines frequency-tunable transmons and tunable couplers. The available primary abstract motivates an operating-frequency allocation algorithm balancing coherence and control crosstalk.

**Цитаты.**

> frequency-tunable transmon qubits with tunable couplers
>
> — Establishes both kinds of hardware tunability. [Abstract](https://link.springer.com/article/10.1007/s11433-024-2527-3)

> approximately 99.9% single-qubit fidelity
>
> — Identifies the scope of the measured fidelity. [Abstract](https://link.springer.com/article/10.1007/s11433-024-2527-3)

#### Origin and control of ZZ couplings in superconducting qubits

2024 · Simon Pettersson Fors, Jorge Fernández-Pendás, Anton Frisk Kockum · [Paper](https://arxiv.org/abs/2408.15402)

**TLDR.** Diagrammatic perturbation theory and numerical state assignment identify three types of low-ZZ regions and nearby strong-ZZ regions in the modeled circuit.

**Ответ на вопрос.** Two hardware-fixed transmons are linked by direct capacitance and by a capacitively connected transmon coupler. External flux through the coupler SQUID changes its Josephson energy and frequency, tuning the combined effective ZZ interaction. The authors choose this common experimental configuration as a case study and predict nearby weak- and strong-ZZ regions for idling and potential adiabatic controlled-phase gates.

**Цитаты.**

> two fixed-frequency transmon qubits and a flux-tunable transmon coupler
>
> — Identifies fixed hardware frequencies and a separate control element. [Section I](https://arxiv.org/html/2408.15402)

> most common architecture in experiments
>
> — States why this configuration was selected for analysis. [Section III](https://arxiv.org/html/2408.15402)

#### Quantum error correction below the surface code threshold

2024 · Google Quantum AI and Collaborators et al. · [Paper](https://doi.org/10.1038/s41586-024-08449-y)

**TLDR.** The two Willow processors run surface-code memories using native CZ gates of 42 ns on the 105-qubit processor and 37 ns on the 72-qubit processor. The distance-7 result of 0.143% ± 0.003% is a logical error per correction cycle.

**Ответ на вопрос.** Willow uses CZ gates and optimized frequency trajectories for single- and two-qubit gates. The authors tie their frequency optimization to coherence and avoidance of collisions with two-level-system defects. Their evidence concerns processor operation and error correction.

**Цитаты.**

> We optimize single- and two-qubit gate frequency trajectories
>
> — Identifies frequency control in gate operation. [Supplementary Section II.1](https://arxiv.org/html/2408.13687)

> entangling operations using CZ gates
>
> — Identifies the experimental entangling gate. [Supplementary Section I](https://arxiv.org/html/2408.13687)

#### Quantum supremacy using a programmable superconducting processor

2019 · Frank Arute et al. · [Paper](https://doi.org/10.1038/s41586-019-1666-5)

**TLDR.** Nearest neighbors share a direct capacitive path and an opposing virtual path through a flux-tunable transmon. Adjusting the coupler frequency cancels the net XY coupling strength at an idle bias. The experiment turns on roughly 20 MHz in magnitude for a 12 ns interaction.

**Ответ на вопрос.** Sycamore flux-tunes neighboring SQUID transmons into resonance for iSWAP-like gates and independently pulses the coupler. The authors choose capacitive coupling for simpler layout and scaling. The adjustable off point permits smaller idle detunings and qubit-frequency excursions while retaining strong on-state coupling for fast gates.

**Цитаты.**

> simpler to layout and scale
>
> — Gives the stated reason for the capacitive topology. [Author supplement, Section I](https://juser.fz-juelich.de/record/884794/files/Schluesseltech_210.pdf#page=67)

> net zero qubit-qubit coupling at a specific flux bias
>
> — Identifies the cancellation point. [Author supplement, Section II](https://juser.fz-juelich.de/record/884794/files/Schluesseltech_210.pdf#page=67)

#### Realization of High-Fidelity CZ and Z Z -Free iSWAP Gates with a Tunable Coupler

2021 · Youngkyu Sung et al. · [Paper](https://doi.org/10.1103/physrevx.11.021058)

**TLDR.** Interleaved randomized benchmarking gave native two-qubit interaction fidelities of 99.76 ± 0.07% for the 60 ns CZ and 99.87 ± 0.23% for the 30 ns ZZ-free iSWAP. The iSWAP estimate subtracts the contribution of the single-qubit corrections.

**Ответ на вопрос.** The device pairs a hardware-fixed transmon with a flux-tunable transmon. Flux adjusts a capacitively connected SQUID-transmon coupler so that mediated exchange cancels direct exchange at the off point. The gate pulses tune both the flux-tunable qubit and the coupler. The authors seek lower parasitic coupling and frequency crowding, then use multilevel control to suppress CZ leakage and engineer the coupler anharmonicity to cancel unwanted ZZ during iSWAP.

**Цитаты.**

> the frequencies of qubit 2 (QB2) and the coupler (CPLR) are tunable
>
> — QB2 and the coupler are tunable. [Section II, Fig. 1 device description](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.11.021058)

> destructive interference
>
> — Direct and mediated exchange allow the interaction to be switched off. [Section II, discussion before Fig. 1](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.11.021058)

#### Suppression of static ZZ interaction in an all-transmon quantum processor

2020 · Peng Zhao et al. · [Paper](https://arxiv.org/abs/2011.03976)

**TLDR.** Map ZZ and XY versus coupler frequency and direct coupling, then choose near-zero-ZZ operating points for a numerical iSWAP. The quoted gate behavior is simulated.

**Ответ на вопрос.** The authors select a direct link and a transmon-mediated link so virtual transitions can cancel static ZZ while preserving useful XY coupling strength. Their simulated diabatic iSWAP varies the coupler frequency and Q2 while Q1 stays at 6.50 GHz. They also discuss static ZZ suppression at a fixed operating point in a fixed-coupling architecture.

**Цитаты.**

> frequencies of the coupler
>
> — The sentence specifies that the coupler and Q2 are both varied for iSWAP. [Section IV, paragraph after Fig. 4](https://arxiv.org/pdf/2011.03976)

> different virtual transitions and different intermediate states
>
> — Explains how ZZ can be reduced while retaining XY coupling. [Section V, conclusion](https://arxiv.org/pdf/2011.03976)

### Anharmonicity engineering for ZZ suppression

Circuit or parameter choices control cancellation between conditional energy shifts. Positive anharmonicity can sit on the coupler or on one of the computational qubits. The microwave-driven work analyzes cancellation during the gate.

#### Complementing the transmon by integrating a geometric shunt inductor

2024 · Simone D. Fasciati et al. · [Paper](https://arxiv.org/abs/2410.10416)

**TLDR.** Conditional Ramsey bounds static ZZ below 5 kHz at the suppression point. At a different off-sweet-spot bias, an RF sideband pulse and an active ZZ cancellation tone implement a 75 ns CZ. Interleaved randomized benchmarking gives 95.8% ± 1.3% fidelity, mainly limited by IST coherence at that bias.

**Ответ на вопрос.** The measured pair consists of a tunable gradiometric transmon and a flux-tunable inductively shunted transmon (IST) linked by a fixed capacitor. The authors tune the IST bias to suppress static ZZ with opposite-sign anharmonicities, and separately hold it at another bias while an RF tone drives first-order sideband interactions through its cubic nonlinearity. The authors cite fabrication simplicity, low coherent error and a range of available gates as reasons to use the IST.

**Цитаты.**

> tunable gradiometric transmon coupled to an IST via capacitive arms
>
> — Establishes companion qubit tunability and link topology. [Fig. 3a caption](https://arxiv.org/html/2410.10416)

> active cancellation tone
>
> — Establishes separate static-ZZ cancellation for the demonstrated CZ. [Text accompanying Fig. 4d](https://arxiv.org/html/2410.10416)

#### High-Contrast Z Z Interaction Using Superconducting Qubits with Opposite-Sign Anharmonicity

2020 · Peng Zhao et al. · [Paper](https://doi.org/10.1103/physrevlett.125.200503)

**TLDR.** The proposed CZ acquires conditional phase through a full Rabi cycle near the two-excitation resonance. An iSWAP uses the XY interaction. The intrinsic simulated gate metric excludes decoherence. The supplemental capacitor-plus-bus model studies how coupler anharmonicity affects ZZ cancellation.

**Ответ на вопрос.** The main proposal uses a fixed link between a negative-anharmonicity transmon and a positive-anharmonicity capacitively shunted flux qubit, and actively changes the transmon frequency while the other qubit stays parked. The authors choose opposite-sign anharmonicities to cancel competing ZZ contributions at idle while retaining strong conditional phase near a two-excitation resonance and allowing exchange gates with suppressed ZZ. A supplementary comparison includes an effective tunable capacitor, but the simulated gates in the main text use active qubit-frequency control.

**Цитаты.**

> the frequency of qubit a changes
>
> — Shows active computational-qubit frequency control. [Discussion preceding Eq. (3)](https://arxiv.org/pdf/2002.07560)

> opposite-sign anharmonicity
>
> — Identifies the chosen qubit design for high ZZ contrast. [Abstract](https://arxiv.org/pdf/2002.07560)

#### Tunable coupler to fully decouple and maximally localize superconducting qubits

2023 · Lukas Heunisch, Christopher Eichler, Michael J. Hartmann · [Paper](https://arxiv.org/abs/2306.17007)

**TLDR.** The coupler idles below the qubit frequencies. Raising its frequency turns on ZZ for a conditional phase. A 40 ns lumped-element simulation gives 2.2 × 10⁻⁴ process infidelity under the paper’s trace-overlap definition, with decoherence estimated separately.

**Ответ на вопрос.** The modeled transmons are hardware-tunable and held at set frequencies during the CZ, making the scheme an operational analogue for hardware-fixed qubits. Flux adjusts the frequency and anharmonicity of a floating C-shunt flux coupler, whose mediated path combines with a direct capacitance. The authors choose positive coupler anharmonicity at the dispersive idle point to suppress ZZ and maximize computational-state localization, and choose a coupler-only CZ pulse to keep qubit frequencies constant up to dispersive shifts and isolate spectators.

**Цитаты.**

> Two tunable Transmons
>
> — Establishes hardware tunability. [Fig. 2 caption](https://arxiv.org/html/2306.17007)

> keep the qubit frequencies constant
>
> — States the reason for choosing the CZ scheme. [Section IV](https://arxiv.org/html/2306.17007)

> positive anharmonicity of the coupler
>
> — Identifies the feature enabling the joint idle conditions. [Section III](https://arxiv.org/html/2306.17007)

#### ZZ Freedom in Two-Qubit Gates

2021 · Xuexin Xu, M.H. Ansari · [Paper](https://doi.org/10.1103/physrevapplied.15.064074)

**TLDR.** The model includes direct capacitive and bus-mediated coupling. A capacitively shunted flux qubit paired with a transmon can achieve zero static ZZ at finite XY coupling strength through opposite-sign anharmonicities. At suitable drive amplitudes and circuit parameters, drive-induced ZZ can cancel static ZZ in transmon–transmon and hybrid pairs.

**Ответ на вопрос.** The authors propose a cross-resonance-style microwave drive to control parasitic ZZ during the gate. They motivate this approach by the difficulty of canceling static ZZ throughout a processor.

**Цитаты.**

> microwave pulse produces additional ZZ component
>
> — Identifies the drive-controlled term. [Section I](https://arxiv.org/pdf/2009.00485)

> non-zero J interaction
>
> — Shows that static ZZ cancellation can coexist with finite XY coupling strength. [Section III, CSFQ–Transmon pair](https://arxiv.org/pdf/2009.00485)

### Tunable inductive links in gmon devices

A flux-controlled Josephson inductance sets the strength of the link. The gmon papers use it for frequency-crowding mitigation and flexible two-qubit gates.

#### Demonstrating a Continuous Set of Two-qubit Gates for Near-term Quantum Algorithms

2020 · B. Foxen et al. · [Paper](https://doi.org/10.1103/physrevlett.125.120504)

**TLDR.** The experiment combines near-resonant iSWAP-like and conditional-phase gates into a continuous fSim family, with a possible threefold circuit-depth reduction versus standard decomposition. Cross-entropy benchmarking of 525 composite fSim gates gave a purity-limited average two-qubit Pauli error of 3.8 × 10⁻³ per fSim gate.

**Ответ на вопрос.** The gmon experiments use two flux pulses to set the data-qubit detuning and a third to control the XY coupling strength. The authors favor independent coupling control because it permits idling nearer flux-insensitive points, reduces the qubit flux excursions needed for gates and supports stronger coupling for shorter gates.

**Цитаты.**

> Two pulses control the qubit frequencies
>
> — Shows active data-qubit flux control. [Section II, Fig. 1 pulse discussion](https://arxiv.org/pdf/2001.08343)

> turn off the coupling at any detuning
>
> — Supports the stated case for independent coupling control. [Section II](https://arxiv.org/pdf/2001.08343)

#### Qubit Architecture with High Coherence and Fast Tunable Coupling

2014 · Yu Chen et al. · [Paper](https://doi.org/10.1103/physrevlett.113.220502)

**TLDR.** An inductive voltage divider limits added capacitive loss. Adiabatically pulsing the interaction yields a 30 ns CZ with 99.07% fidelity from interleaved benchmarking with the paper’s Pauli-gate protocol.

**Ответ на вопрос.** A flux-controlled Josephson inductance links low-voltage taps on two Xmons. The authors use the taps to preserve coherence and sign-changing XY coupling to reach an off bias, mitigating frequency crowding while enabling fast gates. Their Xmons have individual SQUID flux controls and can be held at selected frequencies using compensation.

**Цитаты.**

> going smoothly through zero
>
> — Identifies the continuous zero crossing of the XY coupling. [Main text after Eq. (3)](https://arxiv.org/pdf/1402.7367)

> placing the coupling circuit at this low voltage node reduces capacitive losses
>
> — States the authors’ coherence rationale. [Main text after Eq. (3)](https://arxiv.org/pdf/1402.7367)

### Resonator-mediated interaction engineering

An auxiliary resonator network determines which interactions are available. The gate architecture uses longitudinal coupling and microwave activation. The quantum simulator uses detuned resonators to engineer density-dependent hopping.

#### Circuit design implementing longitudinal coupling: A scalable scheme for superconducting qubits

2016 · Susanne Richer, David DiVincenzo · [Paper](https://doi.org/10.1103/physrevb.93.134501)

**TLDR.** Circuit symmetry gives longitudinal coupling without varying qubit frequency. A sequence of three microwave-driven sideband transitions gives the proposed phase gate. Appendix B suggests replacing both coupling junctions by SQUIDs to tune or disable the local qubit–resonator interaction. The baseline gate uses the always-on links.

**Ответ на вопрос.** The proposed fixed-frequency grid uses always-on longitudinal qubit–LC-resonator links and capacitive resonator–resonator links. Selective microwave sidebands activate an effective controlled-phase gate on neighboring qubits. The authors motivate the topology by strict locality and frequency reuse, with one qubit frequency sufficient for the grid.

**Цитаты.**

> with a particular pattern of always-on interactions
>
> — Establishes the baseline network design. [Abstract](https://juser.fz-juelich.de/record/824043/files/PhysRevB.93.134501.pdf?version=1)

> two junctions would therefore lead to tunable coupling
>
> — Identifies the optional SQUID variant at the qubit–resonator link. [Appendix B](https://juser.fz-juelich.de/record/824043/files/PhysRevB.93.134501.pdf?version=1)

#### Topological States in Qubit Arrays Induced by Density-Dependent Coupling

2020 · Andrei A. Stepanenko, Mark D. Lyubarov, Maxim A. Gorlach · [Paper](https://doi.org/10.1103/physrevapplied.14.064040)

**TLDR.** Eliminate the detuned auxiliary resonators perturbatively to obtain density-dependent hopping and use the Zak phase to test the topology of the photon-pair bands.

**Ответ на вопрос.** Detuned linear resonators on selected links give a static transmon array occupation-dependent tunneling. The authors use that dependence to engineer topological photon-pair states.

**Цитаты.**

> dependence of the tunneling amplitude on the number of photons
>
> — Defines the dependence as occupation-controlled. [Abstract](https://arxiv.org/pdf/2007.06395)

> inserting auxiliary frequency-detuned resonators
>
> — Identifies the physical implementation proposed for that dependence. [Abstract](https://arxiv.org/pdf/2007.06395)

### Flux control on computational qubits

Qubit flux changes the qubit spectrum. The papers use sweet spots, limited tunability, frequency targeting or shaped qubit flux pulses to manage coherence, frequency placement or leakage.

#### Charge- and Flux-Insensitive Tunable Superconducting Qubit

2017 · Eyob A. Sete, Matthew J. Reagor, Nicolas Didier, Chad T. Rigetti · [Paper](https://doi.org/10.1103/physrevapplied.8.024004)

**TLDR.** An asymmetric SQUID shunted by a Josephson-junction array provides multiple flux sweet spots. The projected dephasing improvement depends on the balance and correlations of global and local flux noise. The study does not measure a two-qubit gate.

**Ответ на вопрос.** The authors engineer flux sweet spots in a tunable flatsonium to limit flux-noise dephasing during fast gates. They cite microwave-activated gates on statically coupled fixed-frequency qubits as an existing approach.

**Цитаты.**

> with engineered flux sweet spots, which we call a flatsonium
>
> — States the proposed single-qubit circuit design. [Section IV, first sentence](https://arxiv.org/pdf/1703.04613)

> with static qubit-qubit couplings
>
> — Identifies the fixed-frequency architecture described as prior work. [Section I, opening paragraph](https://arxiv.org/pdf/1703.04613)

#### Dynamical Sweet Spot Engineering via Two-Tone Flux Modulation of Superconducting Qubits

2022 · Joseph A. Valery, Shoumik Chowdhury, Glenn Jones, Nicolas Didier · [Paper](https://doi.org/10.1103/prxquantum.3.020337)

**TLDR.** Demonstrate parametric CZ gates on two 32-qubit devices. In one collision-limited example, the interleaved randomized benchmarking fidelity rises from 90.02 ± 2.60% to 98.06 ± 0.28% when switching from one tone to two.

**Ответ на вопрос.** The two-tone flux drive acts on a higher-frequency tunable transmon and brings a sideband into resonance with a lower-frequency capacitive neighbor. Both qubit classes are flux-tunable in hardware, and the link capacitance is static. The authors choose two tones to access more dynamical sweet spots, avoid competing resonances and increase useful sideband weights.

**Цитаты.**

> static capacitive coupling between each pair of neighboring qubits
>
> — Identifies a passive link rather than a tunable coupler. [Fig. 2 caption](https://link.aps.org/pdf/10.1103/PRXQuantum.3.020337)

> modulating the higher frequency, higher tunability qubits
>
> — Identifies where the active flux drive is applied. [Fig. 2 caption](https://link.aps.org/pdf/10.1103/PRXQuantum.3.020337)

#### Fast, High-Fidelity Conditional-Phase Gate Exploiting Leakage Interference in Weakly Anharmonic Superconducting Qubits

2019 · M. A. Rol et al. · [Paper](https://doi.org/10.1103/physrevlett.123.120502)

**TLDR.** The bus is undriven. Changing qubit detuning weakly changes the effective XY coupling strength, while access to the avoided crossing activates the entangling interaction. Interleaved randomized benchmarking with leakage measurement gave 99.10 ± 0.16% fidelity and 0.10 ± 0.07% leakage for the 40 ns phase-corrected CZ. This does not demonstrate a separately tunable coupler between hardware-fixed qubits.

**Ответ на вопрос.** Two flux-tunable transmons interact through a fixed-frequency bus resonator. The entangling flux pulse actively shifts the higher-frequency qubit through the |11⟩–|02⟩ avoided crossing twice, with weaker phase-correction pulses applied to both qubits. The authors choose a bipolar net-zero pulse to suppress leakage by interference, echo slow flux noise and reduce sensitivity to long-timescale distortion.

**Цитаты.**

> two transmons coupled via a bus resonator
>
> — Identifies the passive coupling path used in the experiment. [Supplement C.1, first sentence](https://arxiv.org/pdf/1903.02492)

> a pair of flux-tunable transmons
>
> — Confirms that both data transmons are tunable hardware. [Main text, experimental device paragraph](https://arxiv.org/pdf/1903.02492)

#### Flux control of superconducting qubits at dynamical sweet spots

2019 · Nicolas Didier · [Paper](https://arxiv.org/abs/1912.09416)

**TLDR.** Numerical simulations estimate gate infidelity at dynamical sweet spots for a mixed fixed/tunable pair. This is a gate-control proposal, with no experimental gate fidelity or separately tunable coupler between two hardware-fixed qubits.

**Ответ на вопрос.** The proposal uses a capacitively coupled pair comprising one hardware-fixed transmon and one actively flux-modulated transmon. Two-tone flux modulation of the tunable qubit brings an averaged transition or a sideband into resonance to activate iSWAP or CZ through the capacitive interaction. The author chooses two tones to access a continuum of operating frequencies with first-order protection against slow flux noise and flexibility to avoid unwanted resonances.

**Цитаты.**

> tunable transmon and a fixed-frequency transmon
>
> — Identifies the two device types in the modeled pair. [Section III, opening paragraph](https://arxiv.org/pdf/1912.09416)

> slow flux noise is suppressed to first order
>
> — States the reason for bichromatic modulation. [Abstract](https://arxiv.org/pdf/1912.09416)

#### Flux-insensitive qubit from a split transmon shunted with a Josephson junction

2024 · Xiao Geng, Linpan Jiang, Mingjun Cheng, Jianshe Liu, Wei Chen · [Paper](https://doi.org/10.1103/physreva.110.062607)

**TLDR.** Shunt the SQUID of a split transmon with a third Josephson junction. The authors estimate pure dephasing times of about 200 µs at sweet spots when considering critical-current noise alone.

**Ответ на вопрос.** The proposed third Josephson junction gives a split transmon additional flux sweet spots. Those operating points suppress first-order flux sensitivity of the tunable qubit frequency.

**Цитаты.**

> qubit frequencies tuned by external flux
>
> — Establishes that a qubit at a sweet spot is still flux-tunable hardware. [Abstract](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.110.062607)

> by considering only critical current noise
>
> — Qualifies the dephasing estimate. [Abstract](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.110.062607)

#### Precision frequency tuning of tunable transmon qubits using alternating-bias assisted annealing

2024 · Xiqiao Wang et al. · [Paper](https://arxiv.org/abs/2407.06425)

**TLDR.** Characterize two annealed nine-qubit processors. The best reported edge-level interleaved randomized benchmarking fidelity is 99.51 ± 0.20%, and the two devices have median fidelities of 99.00% and 99.22%.

**Ответ на вопрос.** Room-temperature junction annealing sets the maximum frequencies of flux-tunable transmons. An iSWAP drive modulates the higher-frequency qubit to bring the pair into resonance. The authors target small detunings to limit the qubit flux excursion while preserving enough separation to suppress residual ZZ at the coupler’s zero-coupling bias.

**Цитаты.**

> modulating the frequency of the higher-frequency qubits to bring the qubits into resonance
>
> — Establishes that the gate relies on qubit frequency modulation. [Section V, Fig. 6 discussion](https://arxiv.org/html/2407.06425)

#### Tunable superconducting flux qubits with long coherence times

2022 · T. Chang, T. Cohen, I. Holzman, G. Catelani, M. Stern · [Paper](https://arxiv.org/abs/2207.01460)

**TLDR.** The authors report typical gap tunability of ±3.5 GHz. Dielectric loss limits relaxation, and flux noise still limits echo dephasing at the optimal points.

**Ответ на вопрос.** Flux through an asymmetric SQUID changes each flux qubit’s gap. The experiment characterizes the coherence of qubits coupled inductively to a coplanar-waveguide resonator.

**Цитаты.**

> tunable flux qubits inductively coupled to a coplanar waveguide resonator
>
> — The qubits themselves are tunable and the coupling is to a resonator. [Abstract, opening sentence](https://arxiv.org/abs/2207.01460)

#### Tunable Superconducting Qubits with Flux-Independent Coherence

2017 · M. D. Hutchings et al. · [Paper](https://doi.org/10.1103/physrevapplied.8.044003)

**TLDR.** Junction asymmetry limits the flux-to-frequency slope. The authors measured a Ramsey dephasing time of about 15 µs that remained approximately flux-independent over a 340 MHz tuning range. The proposed benefit for cross-resonance comes from frequency placement.

**Ответ на вопрос.** The authors make transmons flux-trimmable by using asymmetric SQUIDs with limited tunability. They motivate this choice by reduced dephasing sensitivity and the option to shift qubit frequencies away from collisions in cross-resonance lattices. Their lattice test device uses passive coplanar-waveguide buses and the paper presents no multiqubit gate or tunable interqubit coupler demonstration.

**Цитаты.**

> qubits with weaker tunability exhibit dephasing that is less sensitive to flux noise
>
> — Gives the measured basis for reducing qubit tunability. [Abstract](https://arxiv.org/pdf/1702.02253)

### Coherent gate and idle errors

These studies quantify spectator phase errors or compare pulse sequences that suppress unwanted evolution. They provide context for the value of hardware isolation.

#### Benchmarking Coherent Errors in Controlled-Phase Gates due to Spectator Qubits

2020 · S. Krinner et al. · [Paper](https://doi.org/10.1103/physrevapplied.14.024042)

**TLDR.** The device uses a nominal nearest-neighbor XY coupling strength of about 4.5 MHz. Ramsey-type experiments and process tomography quantify coherent spectator errors, which can increase when the gate accesses a noncomputational level.

**Ответ на вопрос.** The test device idles qubits at their flux sweet spots and activates a nonadiabatic controlled-phase gate by pulsing one qubit’s flux. The authors quantify conditional-phase errors from spectator-induced dispersive shifts, motivating stronger off-state isolation.

**Цитаты.**

> current pulse to the flux line of one of the qubits
>
> — Shows active data-qubit tuning during the gate. [Device description, pp. 2–3](https://arxiv.org/pdf/2005.05914)

#### Dynamical decoupling for superconducting qubits: a performance survey

2022 · Nic Ezzell, Bibek Pokharel, Lina Tewala, Gregory Quiroz, Daniel A. Lidar · [Paper](https://arxiv.org/abs/2207.03670)

**TLDR.** The survey tests 60 pulse sequences on three superconducting devices. Higher-order universally robust and quadratic sequences generally performed best, and optimizing pulse spacing improved simpler sequences.

**Ответ на вопрос.** The authors compare dynamical-decoupling pulse sequences for preserving quantum states on existing IBM devices.

**Цитаты.**

> in the setting of arbitrary quantum state preservation
>
> — The benchmark target is state preservation. [Abstract, second paragraph](https://arxiv.org/abs/2207.03670)

### Qubit readout and state preparation

These schemes engineer qubit–detector interactions, resonator response or state preparation. Their evidence concerns measurement and preparation.

#### 99.9%-fidelity in measuring a superconducting qubit

2024 · Can Wang et al. · [Paper](https://arxiv.org/abs/2412.13849)

**TLDR.** The authors choose longitudinal coupling for a large readout shift with reduced Purcell decay and unwanted transitions, and use resonator nonlinearity to reduce readout errors. They measured 99.8% readout fidelity in 202 ns without first-stage amplification and estimated above 99.9% after accounting for preparation errors.

**Ответ на вопрос.** A Josephson junction links a transmon to a quarter-wave readout resonator. Applied flux varies the interaction terms and shifts the qubit frequency. The authors choose the nominal zero-flux point to suppress transverse exchange by destructive interference with the capacitive path.

**Цитаты.**

> coupled via a Josephson junction
>
> — Identifies the coupling element between the qubit and its readout resonator. [Introduction, design paragraph before Fig. 1](https://arxiv.org/html/2412.13849)

> They interfere destructively
>
> — Identifies cancellation of the transverse contributions. [Fig. 1 and Eq. (1) discussion](https://arxiv.org/html/2412.13849)

#### Fast Microwave-free State Preparation and Measurement of Superconducting Qubits

2026 · R. Abraham et al. · [Paper](https://arxiv.org/abs/2609.01334)

**TLDR.** Figure 1 shows an inductive connection and the authors also describe a capacitive option. The sweep transfers an excitation into the flux qubit and converts it to a circulating-current state. The approximately 10 ns result concerns preparation and measurement, with combined errors reported for the device distribution.

**Ответ на вопрос.** The authors flux-sweep a separate readout qubit through an engineered avoided crossing with the computational mode to switch on state transfer for preparation and readout. A large idle detuning limits hybridization during gate operations, and a large swap gap enables rapid adiabatic transfer.

**Цитаты.**

> swept through an engineered swap gap
>
> — Shows interaction activation by sweeping the readout flux qubit. [Text accompanying Fig. 1D](https://arxiv.cnoctave.top/pdf/2609.01334#page=1)

> mitigating any loss from the hybridization of the modes
>
> — States the rationale for large idle detuning. [Text accompanying Fig. 1](https://arxiv.cnoctave.top/pdf/2609.01334#page=1)

#### Fast Quantum Nondemolition Readout by Parametric Modulation of Longitudinal Qubit-Oscillator Interaction

2015 · Nicolas Didier, Jérôme Bourassa, Alexandre Blais · [Paper](https://doi.org/10.1103/physrevlett.115.203601)

**TLDR.** Modulation at the readout resonator frequency produces a qubit-state-dependent displacement. The authors favor longitudinal coupling for rapid separation of the readout pointer states and ideal quantum nondemolition measurement.

**Ответ на вопрос.** Flux modulation of a transmon loop activates longitudinal readout coupling and shifts the qubit frequency slightly. The proposed multiqubit layout assigns logical operations to a separate transverse bus.

**Цитаты.**

> modulating the longitudinal coupling at the cavity frequency
>
> — Identifies the readout control. [Abstract](https://circuitqedsherbrooke.ca/wp-content/uploads/2024/07/71_longitudinalreadout.pdf)

> via the bus resonator
>
> — Identifies the path for logic. [Multiqubit architecture](https://circuitqedsherbrooke.ca/wp-content/uploads/2024/07/71_longitudinalreadout.pdf)

#### Inductively shunted transmon qubit with tunable transverse and longitudinal coupling

2017 · Susanne Richer, Nataliya Maleeva, Sebastian T. Skacel, Ioan M. Pop, David DiVincenzo · [Paper](https://doi.org/10.1103/physrevb.96.174520)

**TLDR.** In the symmetric design the capacitive and linear-inductive coupling contributions cancel. External flux selects which parity of the Josephson coupling dominates. The circuit and two-module extension are proposals backed by circuit calculations.

**Ответ на вопрос.** The proposal uses flux through Josephson coupling loops to select transverse or longitudinal coupling between an inductively shunted transmon and its embedded resonator. Flux also affects the modeled qubit frequency. The authors emphasize longitudinal readout and locality, and propose joining modules through capacitively coupled resonators.

**Цитаты.**

> moderate changes in the qubit frequency
>
> — Shows that changing coupling can change the qubit frequency. [Introduction](https://juser.fz-juelich.de/record/842895/files/PhysRevB.96.174520.pdf?subformat=pdfa#page=1)

> capacitive coupling between the resonators
>
> — Identifies the proposed connection between modules. [Physical implementation discussion, Fig. 14d](https://juser.fz-juelich.de/record/842895/files/PhysRevB.96.174520.pdf?subformat=pdfa#page=1)

#### Measurement-induced state transitions across the fluxonium qubit landscape

2026 · Alex A. Chapple, Boris M. Varbanov, Alexander McDonald, Alexandre Blais · [Paper](https://arxiv.org/abs/2604.08515)

**TLDR.** The authors model multiphoton transitions out of the computational states across the fluxonium design space and find lighter fluxoniums less susceptible in simulation. They partly attribute the trend to a lower required qubit–readout coupling at a given dispersive shift.

**Ответ на вопрос.** The study models dispersive readout of fluxonium and examines how circuit parameters affect leakage into higher levels.

**Цитаты.**

> a smaller requisite coupling for a given dispersive shift
>
> — Identifies the readout tradeoff. [Abstract](https://arxiv.org/abs/2604.08515)

#### Measurement-Induced State transitions in Inductively-Shunted Transmons

2026 · Nicholas Zobrist et al. · [Paper](https://arxiv.org/abs/2603.12114)

**TLDR.** An inductive shunt eliminates offset-charge dependence and stabilizes measurement-induced state transitions in fabricated devices.

**Ответ на вопрос.** The authors capacitively couple an inductively shunted transmon to a readout resonator. They choose the strength so the dispersive shift is comparable to the linewidth at the intended flux-insensitive bias.

**Цитаты.**

> Capacitive coupling between the qubits and resonators
>
> — Identifies the coupling as a readout link. [Section II](https://arxiv.org/html/2603.12114)

> at the intended flux insensitive point
>
> — Locates the design target at a qubit bias point. [Section II](https://arxiv.org/html/2603.12114)

#### Pure kinetic inductance coupling for cQED with flux qubits

2024 · Simon Geisert et al. · [Paper](https://arxiv.org/abs/2407.16342)

**TLDR.** A symmetric three-island circuit cancels capacitive contributions. An inductive asymmetry sets readout coupling across devices, and the authors characterize it at the half-flux sweet spot of a flux-dependent qubit.

**Ответ на вопрос.** Granular-aluminum kinetic inductance couples a flux qubit to its readout mode. The circuit lets the authors set the dispersive shift independently of the qubit and resonator capacitances.

**Цитаты.**

> dispersive coupling is entirely mediated by a kinetic inductance
>
> — Identifies the interaction as dispersive readout coupling and specifies the coupling element. [Abstract](https://arxiv.org/html/2407.16342)

> This can be done entirely geometrically
>
> — The surrounding text describes geometry as the design variable. [Circuit description accompanying Fig. 1c](https://arxiv.org/html/2407.16342)

#### Quantum non-demolition measurement of a superconducting two-level system

2007 · A. Lupaşcu et al. · [Paper](https://doi.org/10.1038/nphys509)

**TLDR.** Probe the hysteretic response of the SQUID resonator twice to test whether the measurement preserves the measured qubit state.

**Ответ на вопрос.** A mutual inductance couples a flux qubit to a nonlinear SQUID resonator for quantum non-demolition measurement. The authors verify the readout using the correlation between consecutive measurements.

**Цитаты.**

> probing the hysteretic behaviour of a coupled nonlinear resonator
>
> — Identifies the coupled element as the measurement detector. [Abstract](https://arxiv.org/pdf/cond-mat/0611505)

> The large correlation between the results
>
> — Identifies the evidence used to validate the readout. [Abstract](https://arxiv.org/pdf/cond-mat/0611505)

### Qubit coherence and protected circuits

These papers examine dielectric participation, dissipation, intrinsic protection or the single-qubit operating regime.

#### Decoherence in a superconducting quantum bit circuit

2005 · G. Ithier et al. · [Paper](https://doi.org/10.1103/physrevb.72.134519)

**TLDR.** NMR-inspired protocols probe decoherence during free and driven evolution and constrain a noise spectral-density model.

**Ответ на вопрос.** The study characterizes decoherence in one quantronium qubit, a split Cooper-pair box with a Josephson-junction readout and charge and flux bias controls.

**Цитаты.**

> a split Cooper pair box
>
> — Identifies the single-qubit circuit in the experiment. [Section II.A](https://pure.royalholloway.ac.uk/ws/files/4707315/PhysRevB.72.134519.pdf#page=1)

> that characterize decoherence
>
> — Identifies the purpose of the experiments. [Abstract](https://pure.royalholloway.ac.uk/ws/files/4707315/PhysRevB.72.134519.pdf#page=1)

#### Experimental Realization of a Protected Superconducting Circuit Derived from the 0 – π Qubit

2021 · András Gyenis et al. · [Paper](https://doi.org/10.1103/prxquantum.2.010339)

**TLDR.** The authors use spectroscopy and a Raman protocol via a higher-lying charge-insensitive level to implement logical operations and measure relaxation and dephasing.

**Ответ на вопрос.** The authors demonstrate coherent control and characterize noise protection in a single soft 0–π qubit.

**Цитаты.**

> a higher-lying charge-insensitive energy level of the device
>
> — Identifies the level used for single-qubit control. [Abstract](https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.2.010339)

#### Moving beyond the Transmon: Noise-Protected Superconducting Quantum Circuits

2021 · András Gyenis et al. · [Paper](https://doi.org/10.1103/prxquantum.2.030101)

**TLDR.** Survey the theory and early experiments on intrinsic protection against bit and phase flips, including multimode and hybrid circuits.

**Ответ на вопрос.** The perspective reviews how circuit design and protected encodings reduce the noise sensitivity of superconducting qubits while retaining control.

**Цитаты.**

> computational states are largely decoupled from local noise channels
>
> — Identifies the focus as noise protection at the qubit level. [Abstract](https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.2.030101)

#### Parameter optimization for the unimon qubit

2025 · Rostislav Duda, Eric Hyyppä, Olli Mukkula, Vasilii Vadimov, Mikko Möttönen · [Paper](https://doi.org/10.1103/7yvd-z6hk)

**TLDR.** Analytical approximations and numerical modeling project single-qubit gate fidelity above 99.99% for an optimized design under the stated noise assumptions.

**Ответ на вопрос.** The authors optimize the isolated unimon Hamiltonian at a half-flux-quantum bias for single-qubit performance.

**Цитаты.**

> theoretically explore the single-qubit gate fidelity
>
> — Identifies both scope and kind of evidence. [Abstract](https://acris.aalto.fi/ws/portalfiles/portal/195997304/Parameter_optimization_for_the_unimon_qubit.pdf#page=2)

#### Surface participation and dielectric loss in superconducting qubits

2015 · Chen Wang et al. · [Paper](https://arxiv.org/abs/1509.01854)

**TLDR.** Varying qubit geometry and calculating surface participation with finite-element simulations revealed an approximately proportional relation between relaxation rates and surface participation.

**Ответ на вопрос.** The experiment links relaxation in 3D-cavity transmons to the fraction of electric-field energy stored near material interfaces.

**Цитаты.**

> approximately proportional relation between the transmon relaxation rates and surface participation ratios
>
> — The central result concerns dielectric loss and relaxation. [Abstract](https://arxiv.org/abs/1509.01854)

#### Universal Fidelity Reduction of Quantum Operations from Weak Dissipation

2022 · Tahereh Abad, Jorge Fernández-Pendás, Anton Frisk Kockum, Göran Johansson · [Paper](https://doi.org/10.1103/physrevlett.129.150504)

**TLDR.** A perturbative dissipative model gives an operation-independent fidelity reduction under the stated assumptions and analyzes correlated noise. There is no coupler experiment.

**Ответ на вопрос.** The weak-dissipation result links first-order fidelity loss to operation time and dissipation when ideal evolution stays in the computational subspace. This provides a way to estimate dissipation-related error within that regime.

**Цитаты.**

> the ideal evolution is confined to the computational subspace
>
> — States the condition for applying the formula. [Abstract](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.129.150504)

#### Wiring surface loss of a superconducting transmon qubit

2024 · Nikita S. Smirnov, Elizaveta A. Krivko, Anastasiya A. Solovyova, Anton I. Ivanov, Ilya A. Rodionov · [Paper](https://doi.org/10.1038/s41598-024-57248-y)

**TLDR.** Finite-element simulations and measurements on floating transmons show that junction-region wiring can account for roughly half or more of surface loss depending on design. The paper reports up to 20% improvement in qubit quality factor through wiring optimization.

**Ответ на вопрос.** The authors shorten and widen junction leads to reduce dielectric participation and improve the transmon quality factor.

**Цитаты.**

> up to 20% improvement in qubit quality factor
>
> — The measured improvement concerns coherence-related device quality. [Abstract, final sentence](https://pmc.ncbi.nlm.nih.gov/articles/PMC10973359/)

### Circuit parameters, potentials and quantization

These are methods for extracting capacitance, shaping circuit potentials or quantizing superconducting circuits.

#### Calculation of Coupling Capacitance in Planar Electrodes

2014 · John M. Martinis, Rami Barends, Alexander N. Korotkov · [Paper](https://arxiv.org/abs/1410.3458)

**TLDR.** Compare the planar capacitance calculation with exact formulas and numerical simulations.

**Ответ на вопрос.** The paper derives a method to calculate static coupling capacitance from planar electrode geometry.

**Цитаты.**

> capacitance can be calculated simply and efficiently for electrodes cut
>
> — Identifies the scope as an electrostatic calculation for patterned electrodes. [Abstract](https://arxiv.org/abs/1410.3458)

#### On "Consistent Quantization of Nearly Singular Superconducting Circuits"

2024 · I. L. Egusquiza, A. Parra-Rodriguez · [Paper](https://arxiv.org/abs/2408.05174)

**TLDR.** Use circuit examples and slow–fast analysis to examine variable reduction, parasitic elements and assumptions about compact versus extended Josephson variables.

**Ответ на вопрос.** The comment disputes a claim about eliminating variables using Kirchhoff’s laws when quantizing nearly singular superconducting circuits.

**Цитаты.**

> the need to discard Kirchhoff’s laws to effect variable reductions
>
> — Identifies the methodological claim the comment disputes. [Abstract](https://arxiv.org/html/2408.05174)

#### Symplectic Geometry and Circuit Quantization

2024 · Andrew Osborne et al. · [Paper](https://doi.org/10.1103/prxquantum.5.020309)

**TLDR.** The procedure uses graph theory and symplectic geometry to quantize nondissipative circuits with nonlinear components and external bias, including circuits outside the standard Lagrangian formulation.

**Ответ на вопрос.** The authors develop a general Hamiltonian circuit-quantization method for driven and undriven superconducting circuits, including circuits without a standard Lagrangian.

**Цитаты.**

> a Hamiltonian formulation of nondissipative electrodynamic circuits
>
> — Identifies the scope of the theoretical contribution. [Abstract](https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.5.020309)

#### Trainmon: a framework for reverse engineering potentials in superconducting Qubits

2025 · Saeed Hajihosseini, Seyed Iman Mirzaei, Hesam Zandi, Mohsen Akbari · [Paper](https://arxiv.org/abs/2509.00819)

**TLDR.** Parallel branches of identical Josephson junctions form a cosine-series representation used to approximate quarton and fluxonium potentials.

**Ответ на вопрос.** The method synthesizes single-qubit potentials and evaluates spectra and coherence for model circuits.

**Цитаты.**

> parallel branches of identical Josephson junctions
>
> — Identifies the potential-synthesis circuit. [Abstract](https://arxiv.org/pdf/2509.00819)

### Error correction on a constrained connectivity graph

The study compares code embeddings and noise models for a given heavy-hexagonal connectivity graph.

#### Comparative study of quantum error correction strategies for the heavy-hexagonal lattice

2024 · César Benito, Esperanza López, Borja Peropadre, Alejandro Bermudez · [Paper](https://arxiv.org/abs/2402.02185)

**TLDR.** The study compares SWAP-based surface-code embeddings, subsystem codes and Floquet codes using simulations and device-calibrated noise models. Its preference for an optimized SWAP embedding is a QEC design choice.

**Ответ на вопрос.** The authors report that IBM Heron devices use flux-tunable couplers for controlled-phase gates while retaining heavy-hex connectivity. They describe earlier IBM fixed-frequency devices that use microwave-driven cross-resonance with restricted connectivity and frequency allocation to mitigate spurious resonances, crosstalk and leakage. The reported device details serve as context for comparing error-correction schemes.

**Цитаты.**

> controlled-phase ones with flux-tunable couplers
>
> — Records the Heron gate and coupler change as hardware context. [Section I, Heron paragraph](https://arxiv.org/html/2402.02185)

> crosstalk and leakage errors
>
> — Identifies the stated reason for limiting connectivity in the preceding cross-resonance architecture. [Section I, paragraph before the Heron paragraph](https://arxiv.org/html/2402.02185)

## Paper assignments

| Ref. | Paper | Primary cluster | Scope | Secondary affinities |
| --- | --- | --- | --- | --- |
| 1 | Double-Transmon Coupler: Fast Two-Qubit Gate with No Residual Coupling for Highly Detuned Superconducting Qubits | Flux-controlled double-transmon couplers | direct | — |
| 2 | High-performance multiqubit system with double-transmon couplers: Toward scalable superconducting quantum computers | Flux-controlled double-transmon couplers | direct | — |
| 3 | Realization of High-Fidelity CZ Gate Based on a Double-Transmon Coupler | Flux-controlled double-transmon couplers | direct | — |
| 4 | High-fidelity two-qubit gates with transmon qubits using bipolar flux pulses and tunable couplers | Flux-controlled single-mode couplers and their calibration | adjacent | — |
| 5 | High-precision pulse calibration of tunable couplers for high-fidelity two-qubit gates in superconducting quantum processors | Flux-controlled single-mode couplers and their calibration | adjacent | Anharmonicity engineering for ZZ suppression |
| 6 | Long-distance transmon coupler with CZ gate fidelity above $99.8\%$ | Flux-controlled single-mode couplers and their calibration | adjacent | Anharmonicity engineering for ZZ suppression |
| 7 | Optimizing frequency allocation for superconducting quantum processors with frequency-tunable qubits | Flux-controlled single-mode couplers and their calibration | adjacent | — |
| 8 | Origin and control of ZZ couplings in superconducting qubits | Flux-controlled single-mode couplers and their calibration | direct | — |
| 9 | Quantum error correction below the surface code threshold | Flux-controlled single-mode couplers and their calibration | adjacent | — |
| 10 | Quantum supremacy using a programmable superconducting processor | Flux-controlled single-mode couplers and their calibration | adjacent | Flux control on computational qubits |
| 11 | Realization of High-Fidelity CZ and Z Z -Free iSWAP Gates with a Tunable Coupler | Flux-controlled single-mode couplers and their calibration | adjacent | Anharmonicity engineering for ZZ suppression, Flux control on computational qubits |
| 12 | Suppression of static ZZ interaction in an all-transmon quantum processor | Flux-controlled single-mode couplers and their calibration | adjacent | — |
| 13 | Complementing the transmon by integrating a geometric shunt inductor | Anharmonicity engineering for ZZ suppression | adjacent | Flux control on computational qubits |
| 14 | High-Contrast Z Z Interaction Using Superconducting Qubits with Opposite-Sign Anharmonicity | Anharmonicity engineering for ZZ suppression | adjacent | Flux control on computational qubits, Coherent gate and idle errors |
| 15 | Tunable coupler to fully decouple and maximally localize superconducting qubits | Anharmonicity engineering for ZZ suppression | adjacent | Flux-controlled single-mode couplers and their calibration |
| 16 | ZZ Freedom in Two-Qubit Gates | Anharmonicity engineering for ZZ suppression | adjacent | — |
| 17 | Demonstrating a Continuous Set of Two-qubit Gates for Near-term Quantum Algorithms | Tunable inductive links in gmon devices | adjacent | — |
| 18 | Qubit Architecture with High Coherence and Fast Tunable Coupling | Tunable inductive links in gmon devices | adjacent | — |
| 19 | Circuit design implementing longitudinal coupling: A scalable scheme for superconducting qubits | Resonator-mediated interaction engineering | adjacent | Qubit readout and state preparation |
| 20 | Topological States in Qubit Arrays Induced by Density-Dependent Coupling | Resonator-mediated interaction engineering | adjacent | — |
| 21 | Charge- and Flux-Insensitive Tunable Superconducting Qubit | Flux control on computational qubits | adjacent | — |
| 22 | Dynamical Sweet Spot Engineering via Two-Tone Flux Modulation of Superconducting Qubits | Flux control on computational qubits | adjacent | Anharmonicity engineering for ZZ suppression |
| 23 | Fast, High-Fidelity Conditional-Phase Gate Exploiting Leakage Interference in Weakly Anharmonic Superconducting Qubits | Flux control on computational qubits | adjacent | Coherent gate and idle errors, Anharmonicity engineering for ZZ suppression |
| 24 | Flux control of superconducting qubits at dynamical sweet spots | Flux control on computational qubits | adjacent | Anharmonicity engineering for ZZ suppression |
| 25 | Flux-insensitive qubit from a split transmon shunted with a Josephson junction | Flux control on computational qubits | background | — |
| 26 | Precision frequency tuning of tunable transmon qubits using alternating-bias assisted annealing | Flux control on computational qubits | adjacent | Flux-controlled single-mode couplers and their calibration |
| 27 | Tunable superconducting flux qubits with long coherence times | Flux control on computational qubits | background | — |
| 28 | Tunable Superconducting Qubits with Flux-Independent Coherence | Flux control on computational qubits | adjacent | — |
| 29 | Benchmarking Coherent Errors in Controlled-Phase Gates due to Spectator Qubits | Coherent gate and idle errors | adjacent | Flux control on computational qubits, Anharmonicity engineering for ZZ suppression |
| 30 | Dynamical decoupling for superconducting qubits: a performance survey | Coherent gate and idle errors | background | — |
| 31 | 99.9%-fidelity in measuring a superconducting qubit | Qubit readout and state preparation | adjacent | — |
| 32 | Fast Microwave-free State Preparation and Measurement of Superconducting Qubits | Qubit readout and state preparation | adjacent | — |
| 33 | Fast Quantum Nondemolition Readout by Parametric Modulation of Longitudinal Qubit-Oscillator Interaction | Qubit readout and state preparation | adjacent | — |
| 34 | Inductively shunted transmon qubit with tunable transverse and longitudinal coupling | Qubit readout and state preparation | adjacent | Resonator-mediated interaction engineering |
| 35 | Measurement-induced state transitions across the fluxonium qubit landscape | Qubit readout and state preparation | background | — |
| 36 | Measurement-Induced State transitions in Inductively-Shunted Transmons | Qubit readout and state preparation | background | — |
| 37 | Pure kinetic inductance coupling for cQED with flux qubits | Qubit readout and state preparation | background | — |
| 38 | Quantum non-demolition measurement of a superconducting two-level system | Qubit readout and state preparation | background | — |
| 39 | Decoherence in a superconducting quantum bit circuit | Qubit coherence and protected circuits | background | — |
| 40 | Experimental Realization of a Protected Superconducting Circuit Derived from the 0 – π Qubit | Qubit coherence and protected circuits | background | — |
| 41 | Moving beyond the Transmon: Noise-Protected Superconducting Quantum Circuits | Qubit coherence and protected circuits | background | — |
| 42 | Parameter optimization for the unimon qubit | Qubit coherence and protected circuits | background | — |
| 43 | Surface participation and dielectric loss in superconducting qubits | Qubit coherence and protected circuits | background | — |
| 44 | Universal Fidelity Reduction of Quantum Operations from Weak Dissipation | Qubit coherence and protected circuits | background | — |
| 45 | Wiring surface loss of a superconducting transmon qubit | Qubit coherence and protected circuits | background | — |
| 46 | Calculation of Coupling Capacitance in Planar Electrodes | Circuit parameters, potentials and quantization | background | — |
| 47 | On "Consistent Quantization of Nearly Singular Superconducting Circuits" | Circuit parameters, potentials and quantization | background | — |
| 48 | Symplectic Geometry and Circuit Quantization | Circuit parameters, potentials and quantization | background | — |
| 49 | Trainmon: a framework for reverse engineering potentials in superconducting Qubits | Circuit parameters, potentials and quantization | background | — |
| 50 | Comparative study of quantum error correction strategies for the heavy-hexagonal lattice | Error correction on a constrained connectivity graph | adjacent | — |

## Related Work

A common implementation uses a flux-tunable coupler between fixed-frequency data transmons. In a single-transmon coupler, magnetic flux through the coupler’s superconducting quantum interference device (SQUID) changes its effective Josephson energy and shifts its mode frequency relative to the data qubits [2, 4, 8]. At idle, destructive interference between direct qubit–qubit exchange and coupler-mediated exchange can reduce the effective XY coupling strength [4]. Static ZZ is a separate design target. It sets the rate at which idle qubits accumulate a conditional phase and can be suppressed by cancellation among multilevel energy shifts. Circuit analysis maps weak-ZZ candidates for idle bias and strong-ZZ settings where a pulse can accumulate the conditional phase for a controlled-Z (CZ) gate. Some narrow zero-ZZ regions involve strong hybridization with excited coupler states and can introduce leakage if the CZ pulse crosses them [8].

The double-transmon designs use two auxiliary transmons connected through a loop containing an additional Josephson junction. Flux through that loop changes the mediated interaction through the coupler modes. An idle bias minimizes ZZ. During CZ, the fast flux pulse acts on the coupler loop alone and activates a large conditional shift. The authors choose this circuit to retain a large on/off ratio at large data-qubit detunings, where the single-transmon parameters studied can leave appreciable residual ZZ or yield slower gates. Large detuning reduces frequency collisions and microwave crosstalk. The data qubits are fixed-frequency single-junction transmons, and coupler-induced dressing can still shift their transition frequencies during the pulse [1, 2, 3]. The two-qubit experiment measured a CZ fidelity of 99.90 ± 0.01% for a 48 ns gate and a residual idle ZZ magnitude of 6.3 kHz in frequency units [3]. In a separate three-qubit simulation without decoherence, the double-transmon design gave lower residual interactions and higher gate accuracy than the single-transmon design for the circuit parameters studied [2].

With flux-tunable data transmons, the allocation of flux pulses also determines how the gate operates. In the simulated floating capacitively shunted flux-qubit design, the authors chose positive coupler anharmonicity at idle to obtain vanishing static ZZ and maximize localization of the computational states for the designed circuit and dispersively detuned parameter regime. The data transmons are flux-tunable in the circuit model, and their biases are held fixed while a coupler-only flux pulse activates CZ [15]. The long-distance floating-transmon experiment likewise holds its flux-tunable data qubits at their chosen DC biases while the coupler alone receives the fast CZ flux pulse. Its two waveguides preserve coupling across millimeter-scale spacing and leave room for readout circuitry. The authors choose the qubit DC biases to balance gate speed against drive crosstalk [6]. Other demonstrations pulse a data qubit as well as a coupler and use shaped pulses to manage leakage and residual interactions [4, 11]. Coupler-pulse predistortion and spectator-phase measurements further show the importance of reproducible flux control and isolation during neighboring gates [5, 29].

A separate proposal obtains selectable entangling operations with fixed-frequency qubits by coupling them longitudinally to an LC-resonator network. Microwave drives select a neighboring pair for a controlled-phase gate while the circuit couplings remain always on. The network confines the driven interaction to the selected pair and allows the same qubit frequency to be reused across the grid [19].

### References

- [1] Double-Transmon Coupler: Fast Two-Qubit Gate with No Residual Coupling for Highly Detuned Superconducting Qubits. [Paper](https://doi.org/10.1103/physrevapplied.18.034038)
- [2] High-performance multiqubit system with double-transmon couplers: Toward scalable superconducting quantum computers. [Paper](https://doi.org/10.1103/physrevapplied.22.024057)
- [3] Realization of High-Fidelity CZ Gate Based on a Double-Transmon Coupler. [Paper](https://doi.org/10.1103/physrevx.14.041050)
- [4] High-fidelity two-qubit gates with transmon qubits using bipolar flux pulses and tunable couplers. [Paper](https://arxiv.org/abs/2509.04965)
- [5] High-precision pulse calibration of tunable couplers for high-fidelity two-qubit gates in superconducting quantum processors. [Paper](https://arxiv.org/abs/2410.15041)
- [6] Long-distance transmon coupler with CZ gate fidelity above $99.8\%$. [Paper](https://arxiv.org/abs/2208.09460)
- [8] Origin and control of ZZ couplings in superconducting qubits. [Paper](https://arxiv.org/abs/2408.15402)
- [11] Realization of High-Fidelity CZ and Z Z -Free iSWAP Gates with a Tunable Coupler. [Paper](https://doi.org/10.1103/physrevx.11.021058)
- [15] Tunable coupler to fully decouple and maximally localize superconducting qubits. [Paper](https://arxiv.org/abs/2306.17007)
- [19] Circuit design implementing longitudinal coupling: A scalable scheme for superconducting qubits. [Paper](https://doi.org/10.1103/physrevb.93.134501)
- [29] Benchmarking Coherent Errors in Controlled-Phase Gates due to Spectator Qubits. [Paper](https://doi.org/10.1103/physrevapplied.14.024042)

## Similarity evidence

Workers made 150 cross-packet judgments. 34 paper pairs received a positive vote and had mean confidence of at least 0.5. Secondary affinities come from these votes. Membership in a primary cluster reflects the circuit or method the paper studies and how it relates to the question.

- [1, 2] · 2 similar and 0 dissimilar votes · mean confidence 0.99. Both use two coupler transmons joined through a shared Josephson loop with an added junction. A flux bias suppresses idle ZZ between highly detuned hardware-fixed data transmons, and a coupler-loop pulse activates ZZ for CZ. The multiqubit study extends the same mechanism to neighboring couplers.

- [10, 11] · 2 similar and 0 dissimilar votes · mean confidence 0.99. Both use a direct capacitor and an opposing virtual exchange path through a flux-tunable transmon to null the XY coupling strength at idle. Both change data-qubit frequencies and coupler bias for exchange gates. Sycamore uses flux-tunable data transmons, while the comparison device has one hardware-fixed transmon and one flux-tuned transmon.

- [17, 18] · 2 similar and 0 dissimilar votes · mean confidence 0.98. Обе работы используют gmon, где магнитный поток через соединительный переход Джозефсона меняет силу XY-связи и позволяет обнулить её. В обеих схемах частоты кубитов аппаратно перестраиваются. В первом эксперименте кубиты можно удерживать на выбранных частотах с компенсацией, а во втором их частоты активно меняют для вентилей семейства fSim.

- [22, 24] · 2 similar and 0 dissimilar votes · mean confidence 0.98. Both use two-tone flux modulation of one data transmon to reach a parametric gate resonance across a static capacitive link at a dynamical sweet spot. The proposal pairs a hardware-fixed transmon with a tunable one, while both qubit classes in the experiment have flux-tunable hardware.

- [6, 15] · 2 similar and 0 dissimilar votes · mean confidence 0.97. В обеих схемах прямая ёмкостная связь дополнена путём через плавающий посредник. Его частота ниже частот кубитов в режиме покоя, а отдельный импульс потока усиливает ZZ для CZ. Аппаратно перестраиваемые кубиты при этом удерживают при заданных смещениях. В первой работе используется потоковый посредник с ёмкостным шунтом и положительной ангармоничностью в режиме покоя. Во второй используется трансмон с волноводными удлинителями.

- [11, 12] · 2 similar and 0 dissimilar votes · mean confidence 0.97. Both use a direct link in parallel with a flux-tunable transmon-mediated link and tune the coupler and one data qubit for iSWAP while suppressing ZZ. The experiment identifies destructive interference of direct and mediated exchange at idle. Its second qubit is actively flux-tuned, as is Q2 in the simulation.

- [8, 12] · 2 similar and 0 dissimilar votes · mean confidence 0.96. Both model direct capacitance in parallel with a flux-tunable transmon path and vary the coupler frequency to find low-ZZ operating regions. The ZZ-control study treats two hardware-fixed data transmons, while the static-ZZ study varies Q2 along with the coupler in its iSWAP example.

- [5, 6] · 2 similar and 0 dissimilar votes · mean confidence 0.95. Адиабатический CZ в первой работе и диабатический CZ во второй включают условную фазу быстрым импульсом потока только на трансмоне-посреднике. В обоих случаях аппаратно перестраиваемые кубиты удерживают при заданных смещениях. Диабатический протокол первой работы дополнительно импульсно перестраивает один кубит.

- [8, 11] · 2 similar and 0 dissimilar votes · mean confidence 0.94. Both place a flux-tunable SQUID-transmon coupler in parallel with a direct capacitive link and use the coupler spectrum to control multilevel ZZ contributions. The model tunes ZZ using the coupler alone with two hardware-fixed transmons. The gate experiment uses a mixed fixed/tunable pair and actively tunes Q2.

- [21, 25] · 2 similar and 0 dissimilar votes · mean confidence 0.93. Both shunt a split Josephson circuit with an additional Josephson element to engineer multiple sweet spots along a flux-tunable qubit spectrum. Flatsonium uses a junction array and the split-transmon proposal uses a single junction. The similarity concerns single-qubit noise protection, and both devices remain flux-tunable at the hardware level.

## RW critique

93/100. The draft explains how flux-tunable couplers control interactions between fixed-frequency data qubits and why the double-transmon design was chosen for highly detuned pairs. It distinguishes idle XY exchange from static ZZ, measured performance from simulation, and hardware-fixed qubits from flux-tunable qubits that are either held at a DC bias or pulsed during the gate. The longitudinal-network proposal also distinguishes always-on circuit couplings from a drive-selected entangling interaction.
