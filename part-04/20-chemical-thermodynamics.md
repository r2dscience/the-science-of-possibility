# Chemical Thermodynamics {#sec-chemical-thermodynamics}

**Chemical direction is owned by the reaction enclosure.** A molecule can participate in both directions of a reaction without independently specifying which direction the complete preparation favors. R²D treats the count of compatible enclosing extensions as logically prior to chemical affinity. Holding the reaction repertoire fixed while changing the preparation distinguishes the organization of direction from the molecular mechanism of reaction.

## The direction of a reaction

A chemical equation specifies a stoichiometric relationship, not by itself the direction in which the reaction proceeds. The same enzyme may catalyze a forward and a reverse reaction. A change in reactant or product activity can reverse the thermodynamic direction without requiring a different catalytic mechanism. This is an experimentally accessible instance of the distinction established in Chapter 3: available subordinate transitions and their enclosing directional support are not identical scientific quantities.

For a reaction with stoichiometric coefficients $s_r$ (positive for products), the physical reaction Gibbs energy is

$$
\Delta_r G^{\mathrm{th}}=\sum_r s_r\mu_r=\Delta_rG^\circ+RT\ln Q,\qquad Q=\prod_r a_r^{s_r}.
$$ {#eq-chem-gibbs}

The activities $a_r$ are dimensionless relative to their standard states. Here the chemical potentials and Gibbs energy are molar; $R=N_Ak_B$ is the gas constant, not the native R²D retention coordinate. At fixed temperature and pressure the equilibrium condition is $\Delta_rG^{\mathrm{th}}=0$, so $K_{\mathrm{eq}}=\exp(-\Delta_rG^\circ/RT)$. The thermodynamically favored forward direction has negative reaction Gibbs energy. These statements do not determine a reaction rate.

## The count construction

The count ratio specifies directional support before a concentration or reaction rate is assigned. A kinetic mechanism can realize either direction without being sufficient to select the enclosing preparation.

Consider a fixed total of $N$ admitted positions, classified by species counts $N_r$. Under independent arrangement of otherwise equivalent positions, the multiplicity is

$$
W=\frac{N!}{\prod_r N_r!}.
$$ {#eq-chem-mixing}

The multinomial expression applies only where the enclosing classification admits this permutation count. It is not an instruction to multiply the weights of arbitrary chemically interacting systems. For the simple isomerization $X\rightleftharpoons Y$, one forward step changes $(N_X,N_Y)$ to $(N_X-1,N_Y+1)$. The exact finite count ratio is

$$
\frac{W'}{W}=\frac{N_X}{N_Y+1}.
$$ {#eq-chem-finite-ratio}

In the large-count regime its logarithm approaches $\ln(x_X/x_Y)$, where $x_r=N_r/N$. Thus the ideal mixing contribution has the same logarithmic structure as the activity term in the chemical potential. For reactions with different stoichiometry, the admitted inventory and factorial factors must be specified anew; changes in total population cannot simply be omitted. Nonideal activities require the corresponding interaction-dependent thermodynamic calibration.

The native arrangement count is not the complete chemical landscape. Reservoirs, standard-state energetics, and admissible exchanges define the enclosing support $\Theta_i$. Their effect is represented by $P_i=\ln(\Theta_i/W_i)$. Under the relevant thermal mapping, the complete relative support for two classes can be written

$$
\ln\frac{\Theta_j}{\Theta_i}=-\frac{G_j^{\mathrm{th}}-G_i^{\mathrm{th}}}{k_BT}.
$$ {#eq-chem-support}

Here the free-energy difference is per specified realization, not per mole. The relationship is the equilibrium weighting for the stipulated thermal ensemble; it does not assert that any arbitrary finite count domain must possess a Gibbs energy. In the macroscopic reaction limit a differential forward extent supplies the conventional reaction affinity of @eq-chem-gibbs. Standard-state and chemical activity contributions must be included once, not twice through a separate retention term.

## Constraint and chemical work

For a locally readable transition coupled to an additional externally imposed mechanical load, the R²D occupancy postulate gives

$$
\ln\frac{c_j}{c_i}\approx\ln\frac{\Theta_j}{\Theta_i}-\Delta R.
$$ {#eq-chem-retained}

When the extra retained work is $w_{\mathrm{ret}}$ per realization, a thermal mapping is $\Delta R=w_{\mathrm{ret}}/k_BT$. If the unconstrained forward chemical availability is $g=-\Delta G^{\mathrm{th}}>0$, the log ratio becomes $(g-w_{\mathrm{ret}})/k_BT$. This expression presupposes the specified proportional-realization regime and a consistent partition of chemical and mechanical work. It is not a general formula for occupancies in every chemically driven steady state.

For a single mechanical coordinate $d$ and ideal reversible conversion, $w_{\mathrm{ret}}=Fd$. The balance $Fd=g$ is the familiar reversible work limit. Dissipation, alternative pathways, and incomplete coupling can lower the work realized. A stall condition is not necessarily thermodynamic equilibrium of the whole system.

> **Figure placeholder 20.1.** An isomerization with fixed total inventory: show exact finite forward count ratios, the activity-dependent large-count approximation, and reversal as the reservoir conditions change. Beside it, illustrate an additional mechanical retention coordinate.

## Equilibrium is not inactivity

At balance the net enclosing directional read can vanish despite positive reciprocal recurrence; R²D distinguishes those quantities rather than identifying equilibrium with cessation of occurrence.

At equilibrium a reversible chemical reaction continues to occur microscopically. Detailed balance in a suitable equilibrium kinetic model gives equal opposing fluxes. A catalyst can alter both fluxes without shifting the equilibrium constant. Conversely, a chemically open network may have time-independent concentrations and nonzero cyclic flux. A stationary occupancy therefore does not determine whether the complete system is in equilibrium.

R²D distinguishes possible-count closure, reciprocal occurrence realization and enclosing background increments precisely because these are not interchangeable readings. Chemical potential differences organize the admissible direction; kinetic mechanisms describe the time-dependent realization of that organization. To connect a count relation to a rate requires an independently calibrated recurrence scale and kinetic conditions. Neither a reaction affinity nor an occupancy ratio supplies an activation barrier by itself.

Chemical thermodynamics provides a comparatively direct bridge from the count architecture to experiment. We can change activities, measure populations, measure work, and test their joint relationship. Muscle allows all three measurements to be considered together.

**Canon reading:** Part II, chemical thermodynamics and Gibbs correspondence; Part I, §§3.5–3.6; Addenda 4 and 105. Conventional background: Gibbs, *On the Equilibrium of Heterogeneous Substances* (1876–1878).
