# Agreement, Area and Angle {#sec-agreement-area}

I ask two people to mark four sites independently. Each reports only the number marked. How many ways are there for the reports to agree?

There are sixteen assignments in either copy. I admit all $16^2$ ordered pairs, including pairs in which both people made the same assignment. Group the pairs by the reported number.

| Number marked | 0 | 1 | 2 | 3 | 4 | Total |
|:---|---:|---:|---:|---:|---:|---:|
| Assignments in one copy | 1 | 4 | 6 | 4 | 1 | 16 |
| Pairs in agreement | 1 | 16 | 36 | 16 | 1 | 70 |

We have counted 70 agreements. Only sixteen require identical site assignments. If instead the second person had to copy the first, all sixteen pairs admitted by that instruction would agree. The two lists of possible reports taken separately give us no indication of this difference.

Two geometric comparisons are available in the table. One uses the size of the central cell as a unit of area. The other compares the agreements within a contribution to the agreements it makes with the whole.

## Area before radius

Take $2m$ sites, with $m$ a positive integer. The central count $B_m=\binom{2m}{m}$ is the largest. Divide each count by $B_m$ and give neighboring answers a spacing $1/\sqrt m$ on the imbalance scale. This scale keeps differences of order $\sqrt m$ comparable as we enlarge the system.

The sum of the resulting rectangles is $I_m$. With all pairs admitted, two copies give the product area $U_m$,

$$
I_m=\frac{4^m}{\sqrt m\,B_m},\qquad U_m=I_m^2=\frac{16^m}{mB_m^2}.
$$ {#eq-agreement-area}

For four sites, $m=2$. The joint central count is 36, the total count is 256, and the joint cell has area $1/2$. The answer is $32/9$. We used *all* pairs in the numerator. Counting only agreements there would have given a different area.

How definite is the limit of this construction? Put $L_m=U_m(1-1/(4m))$. Taking the ratio of consecutive central binomial coefficients and canceling gives

$$
\frac{U_{m+1}}{U_m}=1-\frac1{(2m+1)^2},\qquad
L_{m+1}-L_m=\frac{U_m}{4m(2m+1)^2}.
$$ {#eq-agreement-bracket}

The upper end falls from four. The lower rises from three. Their separation $U_m/(4m)$ tends to zero. For four sites we have already enclosed the common limit between $28/9$ and $32/9$.

To recognize the number, expand the factorials. We get $U_m=(2+1/m)\prod_{j=1}^m (2j)^2/[(2j-1)(2j+1)]$. The Wallis product tends to $\pi/2$, so $U_m$ tends to $\pi$. No radius entered the construction. The finite count, its limiting dimensionless area, and a physical area in square meters are three stages of the argument. Doubling our chosen spacing in both directions would multiply the limit by four. A physical application must establish its own scale.

## How far can every contribution stand apart?

Partition one enclosing multiplicity into $n$ nonempty parts. Retain a second label on every entry. Write $v_i(\ell)$ for the number in part $i$ with label $\ell$ and $s=\sum_i v_i$ for the profile of the whole. Counting ordered agreements gives the pairing

$$
A(v,w)=\sum_\ell v(\ell)w(\ell),\qquad
\cos^2\theta_i=\frac{A(v_i,s)^2}{A(v_i,v_i)A(s,s)}.
$$ {#eq-agreement-angle}

The angle represents normalized agreement. For nonnegative profiles it lies between zero and a right angle. The Cauchy–Schwarz inequality gives the upper bound of one on its squared cosine. For a lower bound observe that each agreement within $i$ is an agreement with the whole. Thus $A(v_i,s)\ge A(v_i,v_i)>0$. Cancel one factor to obtain

$$
\cos^2\theta_i\ge\frac{A(v_i,s)}{A(s,s)},\qquad
\min_i\theta_i\le\arccos(1/\sqrt n).
$$ {#eq-simultaneous-angle}

Indeed the fractions on the right of the first inequality sum to one. At least one squared cosine reaches $1/n$. If the smallest angle attains the bound, all the squared cosines must equal $1/n$ and every inequality must be an equality. This requires disjoint sets of readable labels and equal numbers of internal agreements. Those conditions also suffice.

For three parts the bound is about $54.7356^\circ$, the magic angle. Give each part a different label, one entry apiece, and all three attain it. Give them the same label and the three angles are again equal, now at zero.

## A zero we can interpret

Let the three profiles be the cyclic permutations of $(a,b,c)$, with nonnegative counts of positive sum. Their common internal agreement is $Q=a^2+b^2+c^2$. Between any two different profiles the agreement is $C=ab+bc+ca$. Since $(a+b+c)^2=Q+2C$, the common angle satisfies

$$
P_2(\cos\theta)=\frac{3\cos^2\theta-1}{2}=\frac{C}{Q}.
$$ {#eq-cyclic-angle}

Here a zero has a definite meaning. Every cross-agreement has vanished. An angular zero in a measured signal can also arise by cancellation of signed terms. Chapter 37 asks what we can tell when we separate the contributions by energy.

Why did we have three contributions in the first place? We supplied them. To see a comparison in which the number three is determined by the question, we must ask how a partnership can change while both partners' separate counts stay fixed.

## Sources and further reading {.unnumbered}

[Addendum 198](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-198-pi-before-radius.md), §198.1, and [Addendum 206](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-206-pi-before-geometry.md), §§206.1–2, give the imbalance scale and the finite bounds. [Addendum 201](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-201-geometry-matter-and-motion.md) compares recovery of the underlying assignments from pair counts. [Addendum 219](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-219-what-does-the-magic-angle-count.md), Theorems 219.1 and 219.2, proves the angular bound and cyclic identity. See [Addendum 220](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-220-why-three.md) for the dependence on the comparison that selects the contributions.
