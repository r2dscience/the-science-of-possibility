# The Second Law and Renewal {#sec-second-law}

In Chapter 10 we had 600 marked exchanges on either side of a comparison. A clerk is to give each mark a number. Once the clerk has finished with one occurrence the numbers can be used again. How many numbers must be available?

On the first side there are 100 occurrences and six marks in each. Six numbers suffice. On the second there are 50 occurrences and twelve marks in each. A clerk equipped with six numbers can no longer do the job. The equipment has to double although the number of marked exchanges has remained exactly the same.

## The background increment

*Background* is realized count whose subordinate directional classification is unreadable at the enclosing boundary. It is common to the local classes being compared. For a positive background count $b$ write $\Phi=\ln b$. To apply the clerk’s example we must say which count plays this role and why.

For a representative closure orient the comparison so that $\nu_H\geq\nu_L>0$. The logarithmic loss in the directional comparison is

$$
L_\tau=\ln\frac{\nu_H}{\nu_L}=-\ln\eta\geq0.
$$ {#eq-log-loss}

Call the enclosing background counts before and after the comparison $b^-$ and $b^+$. Their logarithmic change is

$$
\delta_{\mathcal C}\Phi_{n+1}=\ln\frac{b^+}{b^-}.
$$ {#eq-background-coordinate}

**Postulate 5. The Second Law of Recursive Counting.** R²D identifies local occurrence-count loss with the corresponding enclosing background increment,

$$
\boxed{\delta_{\mathcal C}\Phi_{n+1}=L_\tau.}
$$ {#eq-second-law-r2d}

In the clerk’s experiment we have assigned the background the least number of labels required to distinguish the marks within each occurrence. When both sides are uniform, counting the common total gives $\nu_H b^-=\nu_L b^+$. This proves the postulated equality in that model. If numbers can be reused, the minimum supply is the largest number of marks on any one occurrence. With unequal group sizes the maximum and mean can differ. Two groups of three marks and a regrouping into one and five still give six marks on each side. Both occurrence counts are two. The minimum supply changes from three to five. That regrouping fails P5 under this assignment.

For the joint construction $b^+/b^-=12/6=2$. The P5 increment is $\ln 2$. The background-associated term in P4 for the unit interval was $\ln(5/4)$ and the entire enclosing reading per recurrence was $\ln(5/3)$. All three values belong to the same model. Substituting any one for another would break it.

## When is an increase necessary?

Now let the next comparison require a particular distinction. Take the eight triples $(s,i,j)$ of binary marks once each. At first read $(s,i)$. Each of four labels covers two cases. To continue, the next reading must tell us whether $s$ agrees with $i$. Write $d=0$ for agreement and $d=1$ for disagreement.

| Reading | Labels | Cases under each label | Determines $d$ |
|:---|---:|---:|:---:|
| Initial $(s,i)$ | 4 | 2 | Yes |
| $A=(i,j)$ | 4 | 2 | No |
| $B=d$ | 2 | 4 | Yes |
| $C=(d,j)$ | 4 | 2 | Yes |

At fixed $(i,j)$ the two values of $s$ give opposite answers. At fixed $(d,j)$ either value of $i$ is possible and each determines $s$.

If the only available readings are $A$ and $B$, every successful continuation doubles the cases per label. Admit $C$ and doubling becomes optional. We could observe $B$ in either experiment. We would have to know which other readings were available to conclude that enlargement was necessary.

More generally, if $M$ cases are initially divided uniformly among $H$ labels and subsequently among $L$ labels, the group size changes by the factor $H/L$. Among successful uniform candidates the least factor is $H/L_{\max}$, where $L_{\max}$ is the greatest number of labels on any successful candidate. This requires at least one successful candidate. The rule identifies what further distinguishable replacement requires under a specified family. To apply it repeatedly we must show that the next enclosure renews that family and supplies the requisite cases.

## Which way does the comparison run?

Within a chain of positive losses, if the background at the end of one comparison is the background at the beginning of the next, it strictly increases. If a complete terminal label determines that count, the label cannot return. A restricted reading can show $A,B,A$ while the background takes the values $1,4,16$. The missing distinction is exactly what a return of the letter fails to preserve.

Even integer backgrounds do not fix the ends of a hierarchy. At a fixed reduced efficiency $s/r$ with $1<s<r$, a chain of $m$ steps multiplies the background by $r^m/s^m$. Coprimality requires an initial multiple of $s^m$, and such a multiple suffices. At $25/36$ we can go from 625 through 900 to 1,296. Let the efficiency alternate between $4/9$ and $9/16$ and the sequence $4,9,16,36,64,\ldots$ can continue indefinitely.

**Postulate 6. Terminal limits and causal orientation.** R²D postulates a smallest realized boundary $B_\alpha$ supplying primitive distinguishable recurrence and a largest presently realized boundary $B_\omega$. The realized terminal path is open. Its final macrostate differs from its initial one. There is no completed terminal closure available to carry to a further presently realized boundary. R²D assigns causal orientation to the unresolved asymmetry of that open path.

This final assignment has content beyond the inequalities. Suppose each link from the terminal comparison either preserves or reverses an orientation. If every comparison is reachable and every route to it has the same reversal parity, the supplied orientation propagates consistently. Reversing the source sign reverses all the answers. Agreement of the links alone leaves that choice open.

## The six comparisons together

The two-level construction supplies an ordered upper passage from 6 to 12 and gives it the role of selecting which local round trips are permitted. Reverse that order in the permission rule and the opposite starting class is selected. The upper order and its action are explicit premises.

| Comparison | Domain | Reading |
|:---|:---|:---|
| P1 | Native members, one visit each | $2/3$ then $3/2$ |
| P2 | First three places per column | $27,\ 24,\ 45$ |
| P3 | Complete ordered pairs | $50/100=1/2$ |
| P4 | Equal recurrence counts, unit upper interval | $\ln(5/3)$ per return |
| P5 | Reusable labels within each occurrence | $\ln(12/6)=\ln 2$ |
| P6 | Two realized levels | Open upper passage, supplied orientation |

We have exhibited a single organization in which the six requirements hold together. So far we have counted everything without a second, a meter or a joule. To ask how long a return takes we must first find something in the world capable of preserving the difference between one return and two.

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §3.10 and Appendix A.4, states P5 and P6. [Addenda 228](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-228-what-must-a-return-renew.md), [229](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-229-does-the-background-count-the-returns.md), [230](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-230-what-survives-the-same-background-increase.md) and [231](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-231-when-must-the-background-increase.md) examine renewal and what an increase preserves. See [OpposedExchange.p5_iff](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/OpposedExchange.lean), [TerminalPath.exact_span](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/TerminalPath.lean), [OrientationSource.reversal_forced](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/OrientationSource.lean) and [JointRealization.simultaneous](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/PartI/R2DPartI/JointRealization.lean).
