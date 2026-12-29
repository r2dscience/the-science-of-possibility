# Gravity and Geometry {#sec-gravity-and-geometry}

Ask me how many points there are at a particular distance from the origin and I will probably ask you for a ruler. Ask me instead how many readings I can make before losing a specified fraction of the central multiplicity and I can begin with the four sites of Chapter 1.

## A shell before a distance

Use three distinguishable groups, each with $2m$ binary places. In each group count the marked places and subtract $m$. For a reading $k$ write

$$
B_m(k)=\binom{2m}{m+k},\qquad q_m(k)=\ln\frac{B_m(0)}{B_m(k)}.
$$ {#eq-shell-deficit}

Assume the groups can be combined freely. Their multiplicities multiply, so their deficits add. Classify a triple by the greatest reference mark it reaches on the increasing list $q_m(0),\ldots,q_m(m)$. For $0\le j<m$ the number of distinct triples in class $j$ is

$$
K_m(j)=\#\left\{\mathbf k:q_m(j)\le\sum_{i=1}^3 q_m(k_i)<q_m(j+1)\right\}.
$$ {#eq-shell-count}

We have changed what counts as one. The underlying binary assignments determined the heights. Each triple of readings in the specified interval now contributes once.

Take $m=2$ and $j=1$. The heights from $-2$ through 2 are $1,4,6,4,1$. Admit a product greater than 36 and at most 144. Any entry of magnitude two makes the product too small. Three zeros make it too large. This leaves every triple of zeros and signed ones except the origin.

| Nonzero entries | Choices of positions | Choices of signs | Product | Distinct triples |
|---:|---:|---:|---:|---:|
| 1 | 3 | 2 | 144 | 6 |
| 2 | 3 | 4 | 96 | 12 |
| 3 | 1 | 8 | 64 | 8 |

The answer is 26. If the receiving relationship identified each triple with its simultaneous sign reversal the answer would be thirteen. Specifying the comparison precedes giving the shell a measure.

## An areal ruler

For $j/\sqrt m\to x>0$, the full shell comparison of Addendum 208 gives $K_m(j)/m\to4\pi x^2$. The fineness of the shell matters to the proof, which we will examine in Chapter 45. Give one finite shell label area $\ell_B^2/m$ using a length standard $\ell_B$ of the common background. In the spherical representation,

$$
\mathcal A_G=\ell_B^2\lim_{m\to\infty}\frac{K_m(j)}{m}
=4\pi\ell_B^2x^2,\qquad r_A=\sqrt{\mathcal A_G/(4\pi)}.
$$ {#eq-grav-areal-radius}

The areal radius is $\ell_B x$. Doubling $x$ at fixed calibration quadruples the area. In a comparison of shells at the same resolution the scale cancels from their area ratio. If two shell counts approach a ratio of nine, the corresponding areal radii approach a ratio of three. That statement would hold even if I had yet to identify $\ell_B$ in meters. A measurement of a circumference or a proper radial interval is a different physical procedure. In curved space one must establish the relationship of those readings to $r_A$.

For a spherical source of mass $M$ the weak-field exterior acceleration has magnitude

$$
g=\frac{G_N M}{r_A^2}=\frac{4\pi G_N M}{\mathcal A_G}.
$$ {#eq-grav-area-law}

Here $G_N$ is the measured gravitational constant. The finite comparison selected the count to which the area unit applies. The gravitational assignment specifies which response to compare with that area. The formula would be unchanged if I began the calculation at the other end. R²D places the enclosing classification first because it determines which triples belong to the shell.

## What two nearby paths retain

A second comparison can reveal something that disappears in following one falling body. Let neighboring freely falling trajectories differ by $\delta\mathbf x$. To first order in their separation, subtracting the two accelerations in a smooth Newtonian potential $\varphi$ gives

$$
\delta\ddot x^i=-\partial_i\partial_j\varphi\,\delta x^j.
$$ {#eq-grav-tidal-newton}

A uniform acceleration cancels. Outside a spherical mass the three principal coefficients are $2,-1,-1$ in units $G_N M/r^3$. A radial separation increases initially from rest while transverse separations decrease. The sum vanishes although the three readings survive separately.

In a smooth relativistic representation the analogous comparison is geodesic deviation. With tangent $u$, separation $\zeta$, proper time $\tau$ and the curvature sign convention shown,

$$
\frac{D^2\zeta^\mu}{D\tau^2}=-R^\mu{}_{\alpha\nu\beta}u^\alpha\zeta^\nu u^\beta.
$$ {#eq-grav-geodesic-deviation}

To represent the response to a complete source, suppose a four-dimensional Lorentzian metric with its Levi-Civita connection, a covariantly conserved total stress-energy tensor and constant couplings. Restrict the geometric expression to $R_{\mu\nu}+a R g_{\mu\nu}+\Lambda g_{\mu\nu}$. Taking its covariant divergence gives $(1/2+a)\nabla_\nu R$ by the contracted Bianchi identity. Permitting nonconstant scalar curvature forces $a=-1/2$. The weak-field calibration then gives

$$
G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G_N}{c^4}T_{\mu\nu},\qquad
G_{\mu\nu}=R_{\mu\nu}-\tfrac12 Rg_{\mu\nu}.
$$ {#eq-grav-einstein}

Conservation constrained the coefficient within the form we admitted. The enclosing comparison must still specify the physical source, including the pressures and fluxes to be retained.

In an orbit we can measure another area. It is the area traced by a line from a focus during a passage. The shell and the sweep have different definitions even when one and the same ruler measures them.

## Sources and further reading {.unnumbered}

[Addendum 190](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-190-the-common-reference-and-the-gravitational-factor-of-four.md), §§190.9–10, and [Addendum 202](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-202-recursive-replacement-before-gravitational-entropy.md), §§202.3–5, specify the reference. [Addendum 208](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-208-multiplicity-before-gravitational-area.md), §§208.1–7, gives the shell count and limiting area. For curvature and source calibration see S. M. Carroll, [*Lecture Notes on General Relativity*](https://arxiv.org/abs/gr-qc/9712019), Chapters 3–4.
