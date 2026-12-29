# The R²D Law {#sec-r2d-law}

I ask a colleague to count the returns of a molecular switch during one shortening step of a muscle. The answer comes back, “Two.” I have one more question. Was it the same switch twice?

If I were counting ATP molecules consumed in an idealized experiment with one hydrolysis per completed turnover, two turnovers would suffice. For the R²D law the distinction is decisive. The law compares the return of one representative peer with the corresponding enclosing occurrences. It requires us to preserve the identity of the comparison long enough to count its repetitions.

## Where to make the two cuts

Choose one enclosing transition class $\chi$ at $B_{n+1}$ and an admitted class of peer closures at $B_n$. Choose a domain $\mathcal D_R$ within which both counts are made. A domain can be a specified collection of complete records. When the records are passages, state what identifies their beginning and end, how a completion crossing a cut is treated and which peer the local counter follows.

For a representative $a$ write

$$
N_a=N_{\mathcal D_R}(\mathcal C_{n,a}),\qquad
N_\chi=N_{\mathcal D_R}(\chi),\qquad
\rho_a=\frac{N_\chi}{N_a}\quad(N_a>0).
$$ {#eq-closure-extent}

Both counters register completed occurrences of their specified kinds. We can have a positive tally of pedal returns before the first circuit of a track is complete. The track counter then reads zero. A ratio of positive state populations cannot tell us whether we have crossed the finish line.

Let $\Delta A_a$ abbreviate the net asymmetry $\Delta P_{n,a,\mathcal C}-\Delta R_{n,a,\mathcal C}$ per representative closure. Local retention uses the productive component alone. At the enclosing boundary the same organized realization is read through an interval $\lambda_{n+1}$ and the total constraint $C_{n+1}=C_{n+1}^{\mathrm{out}}+C_{n+1}^{\Phi}$. The second term is associated with realization of the background.

**Postulate 4. The R²D law.** For these corresponding recurrence readings the weighted expressions agree,

$$
\boxed{\Delta A_a N_a =
 (C_{n+1}^{\mathrm{out}}+C_{n+1}^{\Phi})\lambda_{n+1}N_\chi.}
$$ {#eq-r2d-law}

For $N_a>0$, division gives $\Delta A_a=C_{n+1}\lambda_{n+1}\rho_a$. The count form makes a stringent demand. When $N_\chi=0$ and $N_a>0$, the local net reading must vanish if the law applies to that comparison. A nonzero result would put the assumed correspondence to a test. With both counts zero we learn nothing about the coefficients.

## The representative peer

Suppose $a$ and $b$ are equivalent under the enclosing compatibility for this transition. Either can serve as the local representative. Write the law once for each with the same enclosing interval, constraint, domain and enclosing tally. Eliminating that common expression gives

$$
\Delta A_a N_a=\Delta A_b N_b.
$$ {#eq-peer-invariance}

For positive recurrence ratios the equivalent statement is $\Delta A_a/\rho_a=\Delta A_b/\rho_b=C_{n+1}\lambda_{n+1}$. There is no sum over the peer population. If the comparison does not establish equivalence, keep the separate indices.

For arithmetic let one enclosing completion have $C_{n+1}\lambda_{n+1}=6$. Two different experiments each register two local completions.

| Distribution of completions | Representative tally | Required asymmetry per return |
|:---|---:|---:|
| One peer completes twice | 2 | 3 |
| Two equivalent peers each complete once | 1 | 6 |

In the second experiment either peer supplies the whole representative comparison. Adding their readings would give twelve. This example also shows why simultaneous observation of many molecular switches cannot by itself tell us the recurrence factor for a single switch.

## When can we prove the equality?

Give the two readings a common finite set of entries. Suppose each assigns an additive value to every entry. One partition groups the entries into complete returns of the representative peer. Another groups them into enclosing completions. Assume each group has its calibrated value, respectively $\Delta A_a$ and $C_{n+1}\lambda_{n+1}$.

If the two readings agree in total, summing by the first partition on one side and the second on the other proves P4. A sufficient way to establish that agreement independently is to compare disjoint pairs exhausting the entries, with equal sums on each pair. There are less restrictive ways. What matters is whether the comparisons force the total.

For example, on three entries give the first reading values $(2,2,2)$ and the second $(1,3,1)$. Both adjacent pairs sum to four under both readings. The totals are six and five. The middle entry has participated twice. Its excess has concealed both deficits. A common domain and two perfectly accurate checks have left the comparison undecided.

## The common numerical example

For the column construction, the net local asymmetry is $\ln(4/3)+\ln(5/4)=\ln(5/3)$. Assign a unit interval at the enclosing boundary and equal positive recurrence counts $r$ at both boundaries. The two enclosing terms are calibrated to the changes of the two column counts, giving $C^{\mathrm{out}}=\ln(4/3)$ and $C^\Phi=\ln(5/4)$. The local productive retention used the same $\ln(4/3)$ with signed intervals $+1,-1$. Both sides of P4 now give $r\ln(5/3)$.

The interval, equal recurrence counts and the assignments of the two axes are ingredients of this construction. They tell us how to realize the equality. In a muscle I would want independent ways of measuring the corresponding quantities. In an orbit I can count the returns to perigee. Which enclosing count, if any, has been measured in that same domain?

One tempting answer is to use the growth of the background directly for $C^\Phi$. The next chapter gives us all the numbers needed to try it.

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.7–3.9 and Appendix A.4, defines the recurrence domain, the peer result and both constraint terms. [RecurrenceClosure.positive_iff and from_pairs](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/RecurrenceClosure.lean) give the exact pair criterion and the regrouping proof. [JointRealization.recurrence](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/JointRealization.lean) checks the column construction. [Addendum 218](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-218-when-the-moon-returns.md) examines the orbital comparison.
