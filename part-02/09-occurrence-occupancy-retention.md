# Occurrence, Occupancy and Retention {#sec-constraint-direction}

A site on actin can remain occupied while another site is occupied and vacated repeatedly. One photograph can give the same answer for the two sites. A counter that registers every new attachment can give quite different answers. In a muscle experiment, even the decision to count new attachments requires a criterion for the end of the preceding one.

Take the simplest case on paper. There are four arrangements of one head and six of two among the visible coins. At a total of four heads, each member of the first class admits four completions, and each member of the second admits six. Can the same system give an occurrence ratio of $3/2$ and an occupancy ratio of $9/4$?

## Two readings of realization

Specify a boundary, a realization relation and a domain over which to tally occurrences. Write $\nu_{n,i}$ for the realized occurrence count of class $i$ and $c_{n,i}$ for its realized structural occupancy. For positive counts their logarithmic coordinates are

$$
\tau_{n,i}=\ln\nu_{n,i},\qquad G_{n,i}=\ln c_{n,i}.
$$ {#eq-occ-occup}

For the comparison $i\to k$ we shall usually suppress $n$ and write

$$
\Delta\tau=\ln\frac{\nu_k}{\nu_i},\qquad
\Delta G=\ln\frac{c_k}{c_i}.
$$ {#eq-realization-coordinates}

Both differences are dimensionless. No clock has yet turned $\tau$ into a time. The letter $G$ here has no energy units.

**Postulate 1. Proportional occurrence realization.** For a fixed realization relation at $B_n$ and a sufficiently resolved realization domain, realized occurrence counts proportionally realize the native multiplicity landscape.

$$
\frac{\nu_k}{\nu_i}\approx\frac{W_k}{W_i},
\qquad \Delta\tau\approx\Delta S.
$$ {#eq-proportional-realization}

If every native alternative occurs ten times, the counts in the example are 40 and 60. The ratio is exact. Even a very long tally could give the wrong ratio if it consisted of a repeatable block containing just as many of one class as of the other.

One useful model of resolution admits a finite collection of blocks joined at a finite set of cuts. Measure resolution by the combined tally $\nu_i+\nu_k$. Require the proportion error to fall below any given positive tolerance on *all* admitted records with a sufficiently large tally. If every repeatable circuit with positive tally has the native proportions, removing circuits leaves a path of bounded length in the finite set of cuts. Circuits with zero tally contribute nothing. Only the bounded remainder contributes to the discrepancy. Conversely a circuit with the wrong ratio can be repeated to defeat any sufficiently small tolerance. This test assumes arbitrarily large tallies are possible. The exterior conditions determine which circuits can repeat.

## Productive constraint

An interval of distinguishability $\lambda$ carries an orientation. Reversing the comparison gives

$$
\lambda_{n,k\to i}=-\lambda_{n,i\to k}.
$$ {#eq-oriented-lambda}

Assign $+1$ to the change from one visible head to two. At the local boundary, retention uses the productive component $C^{\mathrm{out}}$ of the enclosing constraint. The remaining local asymmetry is

$$
\Delta R=C_{n+1}^{\mathrm{out}}\lambda_{n,i\to k},
\qquad \Delta A=\Delta P-\Delta R.
$$ {#eq-retention-asymmetry}

**Postulate 2. Asymmetry-biased occupancy realization.** Local asymmetry determines how the realized occurrence relation is expressed as occupancy.

$$
\Delta G=\Delta\tau+\Delta A.
$$ {#eq-occupancy-postulate}

At fixed occurrence ratio, a change in $\Delta A$ changes the occupied log ratio by that same amount. Using P1 and the count identity of Chapter 8 gives

$$
\frac{c_k}{c_i}\approx\frac{\Theta_k}{\Theta_i}\exp(-\Delta R).
$$ {#eq-occupancy-support}

For the chosen total of four, the two occupancies balance at productive constraint $\ln(9/4)$ for a positive unit interval and exact P1. A smaller value favors two heads, a larger one favors one. At this balance $\Delta A=-\ln(3/2)$. Zero change of occupancy can coexist with appreciable local asymmetry.

## Building an occupied comparison

To see exactly where P2 enters, give each native alternative one occurrence and each occurrence a column for each compatible completion. Occupy one place in every column. There are 16 occupied places on one side and 36 on the other. With zero retention, P2 holds. Now occupy only four of the six columns at each occurrence on the second side, retaining all four on the first. The fractions admitted to occupancy are $q_i=1$ and $q_k=2/3$. The occupancy ratio falls to $24/16$. Setting $\Delta R=\ln(q_i/q_k)$ gives precisely this change.

More generally, count incidences between configurations and admitted extensions in each class. With $M$ configurations, constant occupancy $c_j$ per configuration, $T_j$ admitted extensions and mean number $u_j$ of configurations per extension, double counting gives $Mc_j=T_ju_j$. With $T_j=\Theta_jq_j$, equal means give the predicted ratio under the stated retention calibration and exact P1. Unequal means contribute an extra factor $u_k/u_i$. A test has to establish that calibration and the relevant incidences independently. Computing retention from the answer we wish to predict would leave P2 untested.

## A comparison we shall follow across four chapters

Give the first class three native members and the second two. Each occurs once. Each member has a number of columns, each column has a height, and only the first three places in a column are occupied. We now specify two successive contexts.

| Context and end | Members | Columns per member | Height | Occupied places |
|:---|---:|---:|---:|---:|
| Outward start | 3 | 3 | 3 | 27 |
| Outward end | 2 | 4 | 4 | 24 |
| Return start | 2 | 4 | 4 | 24 |
| Return end | 3 | 5 | 3 | 45 |

![One member at each stage. The filled places in a column stop at three even when a fourth place is available. Multiply by the number of native members.](figures/columns.png)

On the outward leg the extension factor grows from 9 to 16. The productive retention is $\ln(4/3)$, from the change of height with fixed cutoff. The remaining asymmetry is $\ln(4/3)$. Multiplying the occurrence ratio $2/3$ by $4/3$ gives $8/9$, exactly $24/27$.

When we return to three members, which of these readings must have returned with them?

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.4–3.5 and Appendix A.4, states P1 and P2. The formal comparisons are [FiniteCuts.finite_iff](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/FiniteCuts.lean), [MatchedExtensions.connected_law](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/MatchedExtensions.lean) and [JointRealization.contexts](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/JointRealization.lean). [Addendum 165](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md), §§165.2–4, supplies the experimental distinction between a measured fraction and the state of a switch.
