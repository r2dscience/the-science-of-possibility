# The Landscape of Possibility {#sec-possibility-landscape}

I have laid out eight coins and covered the last four. One head shows among the four you can see. I propose to exchange a visible tail for a hidden head. Would that leave us in a class with more possible arrangements?

You know all sixteen arrangements of the first four coins. You can enumerate every one of them before I tell you how many heads there are under my hand. You can even tell me in which direction the visible count changes. The answer to my question depends on what the exchange is required to preserve.

## The landscape on either side of my hand

There are four ways to show one head, six ways to show two. With $N$ distinguishable positions and all binary assignments admitted, the ratio of adjacent binomial coefficients gives

$$
\Delta S_{i\to i+1}
=\ln\frac{\binom N{i+1}}{\binom Ni}=\ln\frac{N-i}{i+1}
\qquad (0\leq i<N).
$$ {#eq-binomial-gradient}

This finite difference can be obtained without factorials. In each arrangement with $i$ heads choose one of the $N-i$ tails to turn. Each resulting arrangement can be reached by turning any of the $i+1$ heads back. Counting the marked changes from both ends gives the ratio. The maximum of the native count occurs at the middle, with a tie between the two central classes for odd $N$.

Across all eight places require exactly $J$ heads. The classification remains total head count for every value of $J$. We shall select three different totals under this one rule. If the first four contain $i$ heads, the last four must contain $J-i$. Every arrangement of the first kind can accompany every arrangement of the second. The number of compatible whole arrangements at local count $i$ is

$$
\Theta^{(J)}_{n+1\mid n,i}=\binom4i\binom4{J-i}.
$$ {#eq-eight-coins}

Take a binomial coefficient to be zero when the required number of heads lies outside zero through four.

| Visible heads $i$ | Visible $W_i$ | $J=2$ | $J=3$ | $J=4$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 6 | 4 | 1 |
| 1 | 4 | 16 | 24 | 16 |
| 2 | 6 | 6 | 24 | 36 |
| 3 | 4 | 0 | 4 | 16 |
| 4 | 1 | 0 | 0 | 1 |
| Total | 16 | 28 | 56 | 70 |

![For a fixed total, bar height counts compatible eight-place assignments. Compare the two colored bars in each group.](figures/landscape.png)

Every eight-place arrangement appears in one and only one row of its column. Counting it directly gives a check on the table,

$$
\sum_{i=0}^4\binom4i\binom4{J-i}=\binom8J.
$$ {#eq-vandermonde}

For $J=2$ the exchange brings the only hidden head into view. There were four possible locations for it. Afterward every hidden coin must show a tail. The increase in visible alternatives, from four to six, is more than offset by the loss of that fourfold choice. The complete ratio is $6/16=3/8$.

For $J=3$ the exchange interchanges the two halves’ head counts and leaves the whole count at 24. For $J=4$ it brings both halves to the middle of their landscapes. The complete ratio is $36/16=9/4$.

## The enclosing contribution

Suppress the fixed indices and write $\Theta_i$ for the complete count. For positive $W_i$ the quotient $K_i=e_i=\Theta_i/W_i$ gives the mean number of distinct completions per native member when we count distinguishable pairs. In our example it gives the exact number for each. For positive $K_i$, put $P_i=\ln K_i$. Express the local contribution of the enclosure by the difference

$$
\Delta P_{i\to k}
=\ln\frac{\Theta_k/W_k}{\Theta_i/W_i}.
$$ {#eq-possibility-difference}

For these logarithms both native and complete counts must be positive. An arbitrary common reference cancels. Restoring the native term gives the identity

$$
\Delta S+\Delta P=\ln\frac{\Theta_k}{\Theta_i}.
$$ {#eq-complete-support}

There is a useful precaution in reading $P$. Both factors in the eight-coin product were fixed by the enclosing comparison. Subtracting $\ln W_i$ in the definition leaves the additional contribution beyond the native multiplicity. Adding the full $\ln\Theta_i$ to $\ln W_i$ would count the visible choices twice.

| From one head to two | Native ratio | Completion ratio | Complete ratio |
|:---|---:|---:|---:|
| Total two | $3/2$ | $1/4$ | $3/8$ |
| Total three | $3/2$ | $2/3$ | $1$ |
| Total four | $3/2$ | $3/2$ | $9/4$ |

There is a difference between knowing that the exchange preserves the total and knowing which total it preserves. The first gives the permitted type of change. The second gives the particular landscape on which that change is made.

## The first question about realization

We have counted endpoints. The number of routes connecting two endpoints would require a further specification. For instance, if every pair of positions on opposite sides can exchange, a one-head visible arrangement has three visible tails and $J-1$ hidden heads available. Restrict exchanges to matching positions across the two halves and the same row can include arrangements with very different access to the next row.

Even with all pairs available we have made no observation of how often an exchange takes place. Suppose that, at total four, we record three occurrences of the visible two-head class for every two occurrences of the one-head class. Have we contradicted the complete ratio $9/4$? The ratios answer different questions. R²D makes a definite proposal about how the two can enter the same experiment.

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.3–3.5 and Appendix B, defines the landscape and the enclosing contribution. [Addendum 177](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-177-what-did-boltzmann-count.md), §§177.2–3, distinguishes histories from endpoints. [Addendum 233](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-233-mathematics-before-occupancy.md), §§233.1–3, distinguishes a possibility count from an occupied record.
