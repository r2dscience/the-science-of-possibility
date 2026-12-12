# The Landscape of Possibility {#sec-possibility-landscape}

**Enclosing possibility can reverse local support.** The central counterexample to a constituent-sufficient account is a fixed native well with opposite enclosing directional support. The change does not require an altered local multiplicity or a newly invented local mechanism. It requires a changed joint compatibility. The count landscape is not an aggregate product of the subsequent occurrences.

## A local landscape is not an enclosing landscape

The four-position construction yields $W(i)=\binom4i$. Its maximum at $i=2$ is a property of the specified domain, not a destination selected by the coins. The logarithmic landscape $S(i)=\ln W(i)$ is likewise unchanged by any sequence of occupied assignments. For adjacent classes of a general $N$-position system,

$$
\Delta S_{i\to i+1}=\ln\frac{N-i}{i+1}.
$$ {#eq-binomial-gradient}

This finite difference is positive below the central maximum and negative above it (with equal central multiplicities for odd $N$). It supplies native directional support, not a law of time evolution.

Now embed the four positions in an eight-position owner that reads total head count $J$. The selected four positions retain their native multiplicity. Conditional on $J$, their complete compatible count is

$$
\Theta_{n+1\mid n,i}^{(J)}=\binom4i\binom4{J-i}.
$$ {#eq-eight-coins}

The second factor is the compatible extension count. Inadmissible head counts contribute zero. The enclosing relation must be fixed before calculating this expression.

| Local heads $i$ | Native $W(i)$ | $J=2$ | $J=3$ | $J=4$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 6 | 4 | 1 |
| 1 | 4 | 16 | 24 | 16 |
| 2 | 6 | 6 | 24 | 36 |
| 3 | 4 | 0 | 4 | 16 |
| 4 | 1 | 0 | 0 | 1 |
| Total | 16 | 28 | 56 | 70 |

The table is a second construction, distinct from the illustrative extension factors in Chapter 3. It has the advantage that every extension is a binary assignment whose compatibility can be checked directly. From one to two local heads, native multiplicity favors two. At $J=2$ complete compatibility favors one; at $J=3$ it supports both equally; at $J=4$ it favors two. Only the enclosing classification has changed.

Summing the complete counts reconstructs the declared enclosing macrostate's multiplicity by Vandermonde's identity:

$$
\sum_i\binom4i\binom4{J-i}=\binom8J.
$$ {#eq-vandermonde}

This is reconstruction of a specified count, not generation of the enclosing owner by subordinate counts.

> **Figure placeholder 6.1.** Plot the invariant four-position native landscape and the three conditional enclosing landscapes; emphasize the reversal between classes one and two.

## The possibility coordinate

For a nonempty native class, write $e_i=\Theta_i/W_i$ for the compatible extension factor. In the present example it is an integer; in a general domain the ratio can be an average extension count. The logarithmic enclosing possibility coordinate, up to a common reference, can be read through $P_i=\ln e_i$. What matters for a transition is

$$
\Delta P_{i\to k}=\ln\frac{\Theta_k/W_k}{\Theta_i/W_i}.
$$ {#eq-possibility-difference}

The native and across-scale differences satisfy the exact identity

$$
\Delta S+\Delta P=\ln\frac{\Theta_k}{\Theta_i}.
$$ {#eq-complete-support}

For $i=1,k=2,J=2$, $\Delta S=\ln(3/2)$, $\Delta P=\ln(1/4)$, and their sum is $\ln(3/8)$. For $J=3$ the sum is zero. For $J=4$ it is $\ln(9/4)$. Neither probability nor constraint is required for these results.

## When factors multiply

The ability to factor an expression does not certify independent native distinctions. Only the complete enclosing admission relation supplies that certificate. The same marginal counts may therefore encode different physical possibility relations.

Multiplication counts complete independent combinations; addition counts disjoint alternatives within one owner. If the owner admits only pairs $(H,H)$ and $(T,T)$, each marginal has two states but the joint count is two, not four. If all pairs are admitted and natively distinct, the joint count is four. The same marginal cardinalities do not distinguish these cases.

More generally, an admitted relation between local realizations $x$ and complementary records $y$ yields a sum over compatible extensions, with native identification applied where necessary. A product formula is legitimate when the corresponding factor structure is certified. Independence is a feature of the enclosing specification, not something inferred merely from a numerical factorization.

This distinction will become important when we discuss quantum occupancy and composition across boundaries. It already matters in chemistry: a reservoir and a local system can have separately definable states without all combinations satisfying the conserved total.

## From landscape to realization

Nothing in this chapter requires a count to be sampled. A local landscape and the complete compatible counts determine relative possibility before occurrences are observed. The next step is not to add random motion to the coins. It is to specify how the enclosing possibility is expressed and retained in realized occupancy.

**Canon reading:** Part I, §3.5 and Appendix B; Addenda 105, 107 and 120. The eight-position calculation is an illustrative reduction of the nested-coin architecture, not an additional axiom.
