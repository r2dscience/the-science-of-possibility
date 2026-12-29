# Chemical Thermodynamics {#sec-chemical-thermodynamics}

I can reverse the direction favored by a chemical reaction by adding some of its product. I can also hold that product at the higher activity and allow the reaction to do less work against a load. In the second comparison the fraction of molecules in each of two resolved states can stay where it was.

These are two ways of changing a relationship we can measure in muscle. To compare them we have to agree on the direction of the reaction, the amount of material undergoing the change and the mechanical displacement that belongs to that amount.

## One forward change

Let $X\to Y$ be the forward direction of an isomerization. Put six $X$’s and two $Y$’s in eight distinguishable positions. Count every assignment with that composition once. How does the count change when one $X$ becomes a $Y$?

For $N$ positions with species populations $N_r$ summing to $N$, permuting the entries gives $N!$ orders. Permuting the copies of each species among themselves leaves the assignment unchanged. Thus

$$
W=\frac{N!}{\prod_r N_r!}.
$$ {#eq-chem-mixing}

One forward change replaces $N_X!$ by $(N_X-1)!$ and $N_Y!$ by $(N_Y+1)!$. The ratio is

$$
\frac{W'}{W}=\frac{N_X}{N_Y+1}.
$$ {#eq-chem-finite-ratio}

In our preparation $W$ goes from 28 to 56. Start instead from two $X$’s and six $Y$’s. The same chemical change takes us from 28 to 8. This time the ratio is $2/7$.

Even at four of each, the ratio for the next forward change is $4/5$. A move in the opposite direction also gives $4/5$. There is a maximum at the middle composition. If I had substituted $N_X/N_Y$ I would have lost the difference between the maximum and either neighbor. Far from the endpoints at large counts, the logarithm of the exact ratio approaches $\ln(x_X/x_Y)$, where $x_r=N_r/N$. This is the contribution we recognize from ideal mixing.

## What the solution contributes

Allow the same $X$ and $Y$ populations to occupy two different solvents. Their permutation counts can agree. Their compatible solvent arrangements can differ. The ratio of complete counts must include that difference.

Write the reaction with stoichiometric coefficients $s_r$, positive for products and negative for reactants. At fixed temperature and pressure each molar chemical potential has the form $\mu_r=\mu_r^\circ+RT\ln a_r$. The activity $a_r$ is dimensionless relative to the stated standard state for that species. Addition with the stoichiometric coefficients gives the molar Gibbs energy of reaction,

$$
\Delta_r G^{\mathrm{th}}=\sum_r s_r\mu_r=\Delta_rG^\circ+RT\ln Q,\qquad Q=\prod_r a_r^{s_r}.
$$ {#eq-chem-gibbs}

Here $R=N_Ak_B$ is the gas constant. For the isomerization $Q=a_Y/a_X$. The equilibrium value $K_{\mathrm{eq}}=\exp(-\Delta_rG^\circ/RT)$ makes $\Delta_rG^{\mathrm{th}}$ zero. When $Q=K_{\mathrm{eq}}/2$ the forward change is favored by $RT\ln2$ per mole. When $Q=2K_{\mathrm{eq}}$ the reverse change has the same advantage. This prediction needs no change in catalyst. We can test the direction by preparing each side of the equilibrium composition and following the first net change. The size of the change per second would require a separate kinetic measurement.

For a thermal and pressure reservoir maintaining $T$ and $p$, with only pressure–volume work, the entropy received by the surroundings is $-\Delta H_{\mathrm{sys}}/T$. Add the entropy change of the system. The result is $-\Delta G_{\mathrm{sys}}^{\mathrm{th}}/T$. Under the R²D thermal identification this total entropy change in units of $k_B$ reads the change of complete log count,

$$
\ln\frac{\Theta_j}{\Theta_i}
=-\frac{\Delta G_{\mathrm{sys}}^{\mathrm{th}}}{k_BT}
\simeq-\frac{\Delta_rG^{\mathrm{th}}}{RT}.
$$ {#eq-chem-support}

The last comparison is for one stoichiometric event in a preparation large enough to use the differential molar free energy over that step. A small, explicitly counted preparation can require the finite correction we just calculated. The ideal mixing term is already present in ideal activities. We would count it twice if we multiplied the calibrated complete ratio by a second permutation ratio.

## Where the work enters

Suppose we first measure chemical availability without the extra mechanical load. We then couple the reaction to a receiver. Write $w_{\mathrm{ret}}$ for the mechanical energy retained per forward event. For this thermal calibration the local retention difference is $\Delta R=w_{\mathrm{ret}}/(k_BT)$. In the notation of Chapter 9 this is the productive component $C^{\mathrm{out}}$ times the local interval. For the occupancy counts $c_i$ and $c_j$ of the initial and final classes, proportional occurrence realization and the occupancy postulate give

$$
\ln\frac{c_j}{c_i}\approx\ln\frac{\Theta_j}{\Theta_i}-\Delta R.
$$ {#eq-chem-retained}

Use the preparation at $Q=K_{\mathrm{eq}}/2$. The chemical contribution is $\ln2$. A receiver retaining $k_BT\ln2$ per event cancels it. If we double the activity of $Y$ at fixed $X$, that contribution falls to zero. For the same occupancy ratio the receiver must now retain zero. In this comparison we could detect a chemical change entirely by measuring the load.

For reversible transfer to a constant opposing force $F$ over a displacement $\delta$, the work is $F\delta$. If many switches act on the same receiver, I have to determine how much displacement to assign to one exchange. Multiplying the force on the receiver by the full travel of every switch could allocate the same work many times.

## A steady population in a working cycle

Imagine two paths between $X$ and $Y$. In one counting interval ten passages take the first path forward and ten take it back. In a second experiment ten take the first path forward and ten take the second path back. Both restore the composition. Only the latter completes ten circuits around the two paths in one direction. If the second path consumes a reagent on each return, the two preparations can be distinguished by measuring the reagent.

A stationary population therefore leaves a question about renewal. In muscle we can examine the reversible actin-binding comparison, measure the load and follow ATP consumption separately. That is how we can ask which part of a cycle sets the force and which part keeps the cycle available.

## Sources and further reading {.unnumbered}

The Gibbs mapping and thermal calibration are developed in the [R²D Canon](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-ii.md), Part II, §§1.3–1.6 and 3.4–3.11. See [Addendum 164](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-164-where-is-entropy-produced.md), §§164.6–8, for what an observed cycle leaves unresolved, and [Addendum 165](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md), §§165.3–7, for the binding comparison.
