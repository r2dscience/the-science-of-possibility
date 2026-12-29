# What Makes a Return a Clock? {#sec-return-clock}

At the top of a pedal stroke I mark the position of the crank. When the mark reappears at the top I have an excellent indication of where the crank is. I have a very poor indication of how far I have ridden.

Suppose the wheel turns twice for every complete turn of the crank. At the end of a turn both marks return. At the end of a hundred turns both marks return. I can establish the ratio of the turns while riding and lose their entire accumulated count when I stop.

## Who counts the returns?

Let $R(n)$ be the complete surviving record after $n$ returns, including any auxiliary tally I have kept. Call it stable if equal records always remain equal after the same number of further returns. If $R(i)=R(j)$ for $i<j$, then $R(i+k)=R(j+k)$ for every nonnegative $k$. From $i$ onward the reading repeats with period $j-i$ or a divisor of it.

A dial reporting the count modulo twelve is a particularly simple example. A record of five admits 5, 17 and 29 returns. Waiting seven more returns gives the same reading for all three. Adding a second dial reporting the count modulo five postpones the ambiguity to sixty. Neither dial has to be inaccurate for this to happen.

To count a return we need a relationship that can change as the returning distinction is restored. In the laboratory we often provide that relationship by connecting a counter. The counter itself has a range. For a restricted passage the question is whether it can distinguish the counts admitted *during that passage*.

## Two clocks and one passage

Now let two counters register $x$ returns of A and $y$ of B during the same passage. We identify the beginning and end independently of either tally. If each representative return has a fixed positive value in a common calibration, the values must satisfy

$$
x u_A=y u_B,\qquad \frac{u_A}{u_B}=\frac{y}{x}\quad(x,y>0).
$$ {#eq-clock-conversion}

Counts $(2,3)$ and $(4,6)$ on two passages agree. Counts $(2,3)$ and $(4,5)$ cannot both be explained by the same conversion. We would have to examine the specification of the matched passages, the completeness of each tally and the constancy of the units.

If three returns of B match five of C, then two of A must match five of C under the first calibration. In general the product of conversions around a closed route must be one. That condition suffices. Give any one clock a unit, propagate the values along the comparisons, and two routes to the same clock must agree because one followed by the reverse of the other is closed. A connected set of clocks now has a relative calibration. We can still multiply all its units by any one positive constant.

A calibrated reference interval $t_\Phi$ and tally $N^\Phi$ give

$$
\Delta t=t_\Phi N^\Phi.
$$ {#eq-temporal-calibration}

For a local tally $N_B$ over that same positive interval the mean frequency is

$$
f_B=\frac{N_B}{N^\Phi}f_\Phi,\qquad f_\Phi=1/t_\Phi.
$$ {#eq-reference-frequency}

Our five turns in ten beats of Chapter 13 therefore give 50 Hz against a 100 Hz reference and 500 kHz against a 1 MHz reference. The integer comparison survived both calibrations.

## Duration under a change of reference

A clock can encounter different conditions during a passage. Suppose each uniform segment supplies two positive directed increments $p,q$ in common units. Suppose further that the allowed changes of reference act reciprocally, taking them to $p/r,rq$ for any $r>0$. This last permission is substantial. Agreement of the clock conversions above alone does not supply it.

Choose $r=\sqrt{p/q}$. The two readings now coincide at $\sqrt{pq}$. Any duration unchanged by these regroupings must give the segment the value it gives that balanced pair. For joined segments of the same ratio require additivity and nonnegative duration. On the diagonal this gives a nonnegative additive function of a positive real number. Additivity fixes its value on rational multiples of the unit and nonnegativity makes it monotone, so rational bounds fix its value everywhere. In units giving the pair $(1,1)$ one beat, the duration is $\sqrt{pq}$.

What if I retained only the two final totals?

| Passage | First segment | Second segment | Totals | Accumulated beats |
|:---|:---:|:---:|:---:|---:|
| A | $(4,1)$ | $(1,4)$ | $(5,5)$ | 4 |
| B | $(2,2)$ | $(3,3)$ | $(5,5)$ | 5 |

Both endpoint records balance at five. In A the increments that belong together within each segment give two beats apiece. In general Cauchy–Schwarz gives

$$
\sum_i\sqrt{p_iq_i}\le\sqrt{\left(\sum_i p_i\right)\left(\sum_i q_i\right)}.
$$ {#eq-elapsed-paired}

Equality requires a common ratio throughout. Once again a correspondence has disappeared from two perfectly accurate totals. The clock can preserve it by accumulating the segment durations before giving up their identities.

A sufficient tally, a common unit and reciprocal directions now allow us to compare durations. What identifies a difference of readings as spatial and a common advance as temporal? We can ask the question of the four cells we used for depth.

## Sources and further reading {.unnumbered}

[Addendum 225](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-225-what-counts-the-returns.md), §§225.1–4, treats stable readings and periodicity. [Addendum 224](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-224-what-makes-a-return-a-clock.md), §§224.1–7, specifies the common calibration and the independent conditions for reciprocal changes. [Addendum 223](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-223-what-is-duration.md), Theorems 223.1–3, distinguishes accumulated duration from the endpoint interval.
