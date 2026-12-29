# The Thermodynamic Turbine {#sec-turbine}

When a muscle lifts a weight its myosin heads can return to the chemical state in which they began. During a heartbeat blood passes through a chamber that can regain its original volume. In a working engine the gas can recover both its pressure and volume. The three experiments invite the same mistake. We could observe the return with great care and omit the one comparison in which anything was accomplished.

R²D uses the *thermodynamic turbine* to describe a recurring local realization whose opposed branches are compared under enclosing conditions. A symmetric comparison can sustain recurrence. Asymmetry distinguishes what the two branches can accomplish together.

## A return in two contexts

At a fixed native boundary let $\mathcal C$ be a path of classes ending where it began. For positive counts, consecutive ratios cancel.

$$
\sum_{\ell\in\mathcal C}\Delta S_\ell
=\ln\prod_{\ell:i\to k}\frac{W_k}{W_i}=0.
$$ {#eq-native-closure}

That proof requires the same state function each time we use a label. Now take the change from one visible head to two at total four, followed by the return from two to one at total two. The enclosure must permit both contexts and the change between them. For the visible part the two native ratios cancel. The completion ratios are $6/4$ and $4/1$, giving

$$
\Delta P_{\mathcal C}=\ln(3/2)+\ln 4=\ln 6.
$$ {#eq-cycle-possibility}

Use signed intervals $+1$ and $-1$ for the two legs. With the respective productive constraints $C_f^{\mathrm{out}}$ and $C_r^{\mathrm{out}}$, the net asymmetry is

$$
\Delta A_{\mathcal C}=\ln6-(C_f^{\mathrm{out}}-C_r^{\mathrm{out}}).
$$ {#eq-cycle-asymmetry}

Had we made the return at the original total with unchanged productive constraint, both contributions would have canceled.

The columns of Chapter 9 give a second example. On the return leg the height falls from four to three and the number of columns grows from four to five. Thus $\Delta P=\ln(15/16)$, $\Delta R=-\ln(4/3)$ and $\Delta A=\ln(5/4)$. The occupancy ratio is $(3/2)(5/4)=45/24$. Over both legs the state occurrence ratios multiply to one. The local class returns. The occupied count changes from 27 to 45. The net asymmetry is $\ln(5/3)$.

## Counting a completed leg

A second tally is required. Imagine two counters, one incremented for every complete passage admitted on the high-count side $H$, the other for every complete passage on the opposed side $L$. Within the designated comparison let their positive counts be $\nu_H\geq\nu_L$. Define directional efficiency $\eta=\nu_L/\nu_H$.

There is a reason to insist on the counting procedure. If we followed a single two-state switch through a string of exactly alternating, fully observed round trips, its outward and return crossings would have identical totals. To obtain a different ratio we must say which families of completed realizations are being compared.

**Postulate 3. Finite-count directional efficiency under asymmetric closure.** For the binary comparison with positive finite counts $N_i,N_k$, form the opposed factors $\epsilon_H=N_i/(N_k+1)$ and $\epsilon_L=N_k/(N_i+1)$. Under asymmetric closure R²D identifies the efficiency of the completed comparison with their product,

$$
\eta=\frac{\nu_L}{\nu_H}=\epsilon_H\epsilon_L
=\frac{N_iN_k}{(N_i+1)(N_k+1)}.
$$ {#eq-finite-efficiency}

The product lies strictly between zero and one. Each of the two rearranged factors $N/(N+1)$ does. Its logarithmic loss is therefore positive,

$$
L_\tau=-\ln\eta
=\ln(1+1/N_i)+\ln(1+1/N_k).
$$ {#eq-finite-loss}

The inequality follows from arithmetic. The identification of the product with a measured efficiency requires the physical comparison specified by P3.

## A reversible count of the marks

Here is a finite realization. Put two rows of five distinguishable places side by side. Each row shows two heads and three tails. There are ten arrangements of each row, hence 100 ordered central pairs. On the first row mark a head. On the second mark a tail. Reverse both marked entries. The first row now has one head and the second three. There are $5\cdot10=50$ opposed pairs.

| Pair family | Pairs | Marks per pair | Marked comparisons |
|:---|---:|---:|---:|
| Two heads in both rows | 100 | $2\cdot3=6$ | 600 |
| One head and three heads | 50 | $4\cdot3=12$ | 600 |

To undo the exchange, choose a tail in the first row and a head in the second. The two marks tell us exactly which entries to restore. Count each unmarked pair once in its family. We have realized the completed-leg ratio $50/100=1/2$ with $N_i=2,N_k=3$. Every one of the 600 marked comparisons is accounted for.

For restricted families, closure under the forward exchange gives an injection. Equality in the marked count requires that **every permitted reverse mark** lead back into the selected central family. At a split of one and one, there are four central pairs. Keep just two. Both can lead to the single opposed pair, but only two of its four reverse choices lead back. The observed ratio is $1/2$. The product for the full split is $1/4$. We can locate the failure in the missing reverse choices.

The joint model uses the columns for state realization and these pairs for completed legs. Its state ratios are $2/3$ and $3/2$. Its directional efficiency is $1/2$. A sum of differences of one state coordinate around the return must vanish. Identifying that sum with $\ln(1/2)$ would contradict the return. The two ledgers answer different questions about the same organized comparison.

At what rate does one such local return enter the enclosing account? Even the word *rate* suggests a clock we have yet to define. What we need first is a count of corresponding completions.

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.6.3–9 and Appendix A.4, distinguishes the two domains. See [Addendum 164](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-164-where-is-entropy-produced.md) on the turbine and [Addendum 171](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-171-what-counts-as-one-replacement.md) on return. [OpposedExchange.p3_iff and partial_coverage](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/OpposedExchange.lean) treat the marks. [LegConsistency.fit_iff](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/LegConsistency.lean) gives the compatibility conditions for the log coordinates.
