# Statistical Mechanics {#sec-statistical-mechanics}

Give me a record of eight observations of two attachment sites. Tell me that each site attached twice and detached twice, that we saw all four arrangements and that the last change restored the initial arrangement. How often did we see both attached?

The answer matters if I propose to use a count of molecular cycles to predict the population I will measure in a muscle.

## Two returns of the same switches

In the following constructed records a $1$ denotes an attachment. Read the pair immediately before each change. One site changes at a time. The eighth change restores $00$ in each row.

| Return | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| First | 00 | 01 | 11 | 10 | 11 | 01 | 11 | 10 |
| Second | 00 | 01 | 00 | 10 | 00 | 01 | 11 | 10 |

I count three appearances of $11$ in the first row and one in the second. Each return satisfies every condition I gave you. If I read only the number attached, the possible counts for zero, one and two are $1,2,1$. The corresponding tallies in the first row are $1,4,3$. In the second they are $3,4,1$.

Now require the two returns to realize a single comparison in which each arrangement in one row is paired with its complement in the other. Start the first row at its third entry and the second at its first. Follow both cyclically. Each pair agrees with the requirement. Across the two returns we now count $4,8,4$, exactly proportional to the possible counts. Repeating the first row twice would have given $2,8,6$.

What brought the proportion back? Both experiments used sixteen readings. Only one preserved the required correspondence. Without it we could repeat the first row indefinitely and the discrepancy in the proportions would persist. Even then we have tallied visits. Measuring the fraction of time spent with both sites attached requires the durations of those visits.

## What a statistical weight includes

Return to the eight positions of Chapter 8. Suppose we require four heads in all. One head in the first four places admits four arrangements there and four completions in the remaining places. Two heads admit six arrangements and six completions. Thus the relative count is $36/16=9/4$. At two heads in all, the corresponding comparison gives $6/16=3/8$.

Write $S_i=\ln W_i$ for the local entropy and $P_i=\ln(\Theta_i/W_i)$ for the possibility supplied across the boundary. For positive counts, taking differences from $i$ to $j$ gives

$$
\Delta S+\Delta P=\ln\frac{\Theta_j}{\Theta_i}.
$$ {#eq-stat-count-ratio}

The ratio on the right concerns complete possibilities. Under proportional occurrence realization and the occupancy postulate of Chapter 9, with zero difference in retention, we expect $c_j/c_i\approx\Theta_j/\Theta_i$. If we already have a measured distribution we can normalize the $c_i$ directly. Agreement with the normalized complete counts is then a result to explain. The first return above shows how much can depend on where we end the comparison.

## Reading the enclosing count as temperature

Put a small system in thermal contact with a reservoir. The total energy is fixed. Let the local class of energy $E_i$ admit $W_i$ realizations, each compatible with every reservoir realization of energy $E_{\mathrm{tot}}-E_i$. With additive energies the complete count is $W_i\Omega_R(E_{\mathrm{tot}}-E_i)$.

Chapter 3 introduced the thermal approximation. We can now identify the condition under which different classes share one temperature. At fixed reservoir volume and composition the slope of $\ln\Omega_R$ with respect to energy is $1/(k_BT)$. Choose the energy origin so that the relevant exchanges lie in a narrow range over which this slope changes negligibly. To first order,

$$
\ln\Omega_R(E_{\mathrm{tot}}-E_i)
\simeq\ln\Omega_R(E_{\mathrm{tot}})-\frac{E_i}{k_BT}.
$$ {#eq-stat-reservoir}

Give each accessible combined state equal weight. The common factor cancels. Normalizing the resulting exponential weights gives

$$
p_i=\frac{W_i e^{-\beta E_i}}{\sum_j W_j e^{-\beta E_j}},\qquad \beta=(k_BT)^{-1}.
$$ {#eq-stat-boltzmann}

The normalization is exact for these weights. The replacement of a finite reservoir by one slope can be tested by increasing the energy exchanged. A measured change in that slope would tell us where to restore the reservoir count.

## Can I occupy the same mode twice?

Suppose each additional occupancy of a particular mode multiplies its weight by $q>0$. Give the empty mode weight one and count one class at each admitted occupation number $m$. The mean is the weighted sum of the $m$’s divided by the total weight $Z$.

For a mode admitting at most one occupancy,

$$
Z_{\mathrm{ex}}=1+q,\qquad \langle m\rangle_{\mathrm{ex}}=\frac{q}{1+q}.
$$ {#eq-stat-exclusive}

If every nonnegative integer is admitted, the weights $1,q,q^2,\ldots$ have a finite sum for $0<q<1$. Differentiating the sum and multiplying by $q$ weights each term by its occupation number. Division by the sum gives

$$
Z_{\mathrm{rep}}=\sum_{m=0}^{\infty}q^m=\frac{1}{1-q},\qquad
\langle m\rangle_{\mathrm{rep}}=q\frac{d\ln Z_{\mathrm{rep}}}{dq}=\frac{q}{1-q}.
$$ {#eq-stat-repeatable}

At $q=1/2$ the difference can already be seen by allowing just one further entry.

| Admitted occupations | Total weight | Mean occupation |
|:---|---:|---:|
| $0,1$ | $3/2$ | $1/3$ |
| $0,1,2$ | $7/4$ | $4/7$ |
| All nonnegative integers | $2$ | $1$ |

A single binding site that can accommodate one ligand at a time gives us the first sum. It can be occupied thousands of times in succession. The question about the second occupancy concerns the *same* realization of that site.

For an independent mode exchanging energy and particles with a bath, take $q=\exp[\beta(\mu-\epsilon)]$, where $\epsilon$ is the incremental energy and $\mu$ the chemical potential per particle. The first and last rows generalize to the Fermi–Dirac and Bose–Einstein means. Chapter 33 uses the repeatable sum for radiation. Chapter 39 asks what selects the exclusive rule for an electronic mode.

In R²D the enclosing relationship has already settled which combinations can coexist before I begin the sum. Chemistry gives us an opportunity to vary the weight while preserving the alternatives. What would I change in a solution to make a reaction reverse?

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.4–3.5 and 4.3, distinguishes the three counts. [Addendum 214](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-214-what-must-occur-together.md), §§214.2–5, supplies the paired returns. [Addendum 177](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-177-what-did-boltzmann-count.md), §§177.1–3, treats the information lost on replacing a distribution by its multiplicity. The thermal slope is developed in [Canon, Part II](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-ii.md), §§2.4–2.6.
