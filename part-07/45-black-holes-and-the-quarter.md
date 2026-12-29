# Black Holes and the Quarter {#sec-black-holes}

The shell of Chapter 42 had twenty-six labels. Cover the third entry and ask how many pairs admit at least one completion at or below the deficit of the first mark. The origin qualifies. So do the four axial neighbors. Two nonzero entries already cost too much. There are five pairs.

Five is a long way from a quarter of twenty-six. Why should the two counts ever be in the ratio one to four? And if they are, what would connect that result to the entropy of a black hole?

## Two ways to count the same multiplicity

For three binary comparisons retain the definitions $B_m(k)$ and $q_m(k)$ of Chapter 42. In the first measurement take all triples with summed deficit from $q_m(j)$ inclusive to $q_m(j+1)$ exclusive. Their number is $K_m(j)$. In the second, project the entire domain through the mark $j$ onto its first two entries. Since the third can take its peak value at zero deficit, the projected count is exactly

$$
N_m(j)=\#\{(a,b):q_m(a)+q_m(b)\le q_m(j)\}.
$$ {#eq-bh-projection}

In either calculation count each allowed label just once. Now take $j/\sqrt m\to x>0$. On the scale $k=O(\sqrt m)$, expanding the logarithm of the binomial ratio gives $q_m(k)=k^2/m+O(1/m)$ uniformly over each bounded range of the scaled argument. The projected domain therefore approaches a disk on the scaled grid. Its area gives $N_m(j)/m\to\pi x^2$.

There is a subtlety in making the shell comparison. Let $F_m(j)$ count the triples strictly below $q_m(j)$. Then $K_m(j)=F_m(j+1)-F_m(j)$. Knowing only that the count inside a large ball is asymptotic to its volume gives insufficient control of this difference. The error in either volume estimate could exceed the whole shell.

The lattice estimate used in Addendum 208 gives $F_m(j)=(4\pi/3)j^3+o(m)$ on the sequence in question. Its proof bounds the squared radii by $j^2$ plus or minus a bounded amount and uses a sphere counting error smaller than order $j^2$. We can now subtract the estimates and divide by $m$. The cubic difference supplies the factor three,

$$
\frac{N_m(j)}{m}\longrightarrow\pi x^2,\qquad
\frac{K_m(j)}{m}\longrightarrow4\pi x^2.
$$ {#eq-bh-quarter}

## Why a logarithm reads the projected area

At each retained pair give a receiver the central $B_m(0)$ possibilities in place of an adjacent reference with $B_m(1)$ possibilities. Keep the other positions at the same reference. Require that all combinations can occur together, that the enclosing domain covers every assignment, and that further continuations of one assignment count together as one receiving identity. Only then can we write

$$
\ln\frac{W_m^{\mathrm{rec}}}{W_m^{\mathrm{ref}}}
=N_m(j)\ln(1+1/m)\ \longrightarrow\ \pi x^2.
$$ {#eq-bh-receiver}

Each local ratio came from whole counts. The coefficient follows because $m\ln(1+1/m)\to1$. The receiving logarithm approaches a quarter of the scaled shell count. If the second comparison retained every continuation separately we would need their multiplicities as well.

## What the physical assignment contributes

Identify the relevant shell with the horizon and give the common squared length unit the value $\ell_P^2$. The relative logarithm between comparable horizons then reads $\Delta\mathcal A_H/(4\ell_P^2)$. With the entropy unit $k_B$ and the usual choice of additive reference, this has the Bekenstein–Hawking form

$$
\Sigma_H=\frac{k_B\mathcal A_H}{4\ell_P^2},\qquad
\ell_P^2=\frac{\hbar G_N}{c^3}.
$$ {#eq-bh-entropy}

Here $\hbar=h/(2\pi)$. The dimensionless calculation supplied the quarter. It took a separate physical identification to supply the horizon and Planck area.

For a nonrotating uncharged Schwarzschild black hole of mass $M$ the theoretical area and semiclassical temperature are

$$
\mathcal A_H=\frac{16\pi G_N^2 M^2}{c^4},\qquad
T_H=\frac{\hbar c^3}{8\pi G_N k_B M}.
$$ {#eq-bh-schwarzschild}

Substitution and differentiation along this family give

$$
T_H\,d\Sigma_H=c^2\,dM=dE.
$$ {#eq-bh-first-law}

Doubling $M$ quadruples the area and halves the temperature. In terms of the dimensionless entropy $S_H=\Sigma_H/k_B$ and the thermal frequency scale $f_H=k_BT_H/h$,

$$
S_H f_H^2=\frac{c^5}{64\pi^3 G_N\hbar}.
$$ {#eq-bh-frequency-area}

The frequency here is calculated from the temperature. Which completed recurrence of the gravitational enclosure would it tally? That question remains even when the product is known exactly.

## Is a doubling indivisible?

A doubling of the effective multiplicity gives a change $4\ell_P^2\ln2$ in the assigned area. To test whether this supplies a smallest increase, take all the new projected pairs entering at the next mark. Their number is $k_m=N_m(j+1)-N_m(j)>0$. Both marks approach the same scaled $x$, so $k_m/m\to0$. The complete multiplicity ratio $(1+1/m)^{k_m}$ approaches one from above.

Even in the limiting comparison a change from $x$ to $y>x$ gives a ratio $\exp[\pi(y^2-x^2)]$. Divide the interval in *squared* marks into $r$ equal parts. Each ratio is the $r$th root of the original. Every threshold can be approximated with whole marks at common resolution. The continuous family is available before we say which changes a physical horizon realizes.

This limit compares many possible shells at successively finer resolution. It never required that a physical system pass through each one. In particular the logarithm just calculated compares the multiplicities of horizon *states*. The realized background present at a cut and the background production of a passage are distinct comparisons. We cannot substitute one of their increments for a horizon state change without identifying what the receiver must count.

A claim of indivisibility therefore needs a rule for what one completed replacement must preserve. Chapter 47 will supply an example of such a rule. First consider what happens if we hold the available area fixed while renewal continues.

## Sources and further reading {.unnumbered}

[Addendum 202](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-202-recursive-replacement-before-gravitational-entropy.md), §§202.4–5, specifies receiving multiplicity. [Addendum 208](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-208-multiplicity-before-gravitational-area.md), Theorems 208.4–5, gives the lattice estimate and quarter limit. [Addendum 239](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-239-continuous-gravitational-geometry-from-discrete-multiplicity.md), §§239.3–5, proves the subdivision result. For black-hole thermodynamics see R. M. Wald, [*The Thermodynamics of Black Holes*](https://arxiv.org/abs/gr-qc/9912119).
