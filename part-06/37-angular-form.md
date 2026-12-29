# The Angular Form of an Orbital {#sec-quantum-bound-states}

A spectroscopist studying a crystal of manganese sulfide can get two very different answers to the question of whether the electronic response depends on direction. Integrate the manganese $3s\to3d$ signal over the excitation and the intensity is constant within experimental precision. Retain the energy of the excitation and the shape of the spectrum changes as the crystal is turned.

Amorese and colleagues made this comparison in $\alpha$-MnS by nonresonant inelastic x-ray scattering. They used two reference directions for the momentum transfer. In the cubic notation $[100]$ points along an edge and $[111]$ along a body diagonal. The reference spectra distinguish a doublet of $e_g$ symmetry and a triplet of $t_{2g}$ symmetry. The reported separation of their peaks is about $0.78$ eV.

At $22.6^\circ$ from $[100]$ toward the face diagonal $[110]$, the authors fitted the spectrum with weights $0.62$ and $0.38$ on the two reference spectra. I want to calculate those weights. What counts have we combined in reporting just one intensity?

## Count two occurrences together

Take $N$ occurrences divided among three classes with shares $p_x,p_y,p_z$. Admit every ordered pair, including the same occurrence twice. The fraction $C$ in which both belong to the same class is a sum of three squares. Its least possible continuous value is $1/3$, since the sum of the three squared deviations from $1/3$ is nonnegative. Its greatest is one. Measure the excess above equal shares in units of that full interval,

$$
C=p_x^2+p_y^2+p_z^2,\qquad
E=\frac{3C-1}{2},\qquad T=1-E.
$$ {#eq-angular-agreement}

For three equal finite counts we need $N$ divisible by three. For example, the counts $(1,1,1)$ give three agreements among nine ordered pairs. The counts $(1,2,0)$ give five agreements, or one third of the possible increase above the balanced count.

Use $p_x,p_y,p_z$ equal to the squared direction cosines of the probe. This is the geometric identification. The crystal comparison then assigns $E$ to the doublet and $T$ to the triplet. To see exactly what this assignment entails, expand the two contributions,

$$
E=\left(\frac{3p_x-1}{2}\right)^2+\frac34(p_y-p_z)^2,
\qquad T=3(p_xp_y+p_yp_z+p_zp_x).
$$ {#eq-angular-cubic}

The two diagonal contrasts and the three mixed products give five nonnegative terms with sum one. At $[100]$ the first term exhausts the sum. At $[111]$ the three mixed terms divide it equally. These are the angular weights for the specified cubic comparison. The crystal provides the independent identification of the two groups by energy.

## One zero or three equal shares?

Write $p_x=\cos^2\theta$, $p_y=\sin^2\theta\cos^2\phi$ and $p_z=\sin^2\theta\sin^2\phi$. In the scan toward $[110]$ we have $\phi=0$, giving $E=1-\tfrac34\sin^2(2\theta)$. At $22.6^\circ$ this gives $E=0.62238$ and $T=0.37762$. The two numbers round to the reported fit coefficients. Their extra digits describe the calculation. No energy separation in electron volts has been calculated.

Now choose the magic angle, $\cos^2\theta=1/3$. The first square vanishes. The second is $\cos^2(2\phi)/3$.

| Shares | Axial square | Other diagonal square | Total mixed weight |
|:---|---:|---:|---:|
| $(1/3,2/3,0)$ | $0$ | $1/3$ | $2/3$ |
| $(1/3,1/3,1/3)$ | $0$ | $0$ | $1$ |

The same axial zero is compatible with the entire interval from zero to one third for the doublet. To make both diagonal contrasts vanish we need three equal shares. This is the difference between cancellation at one reference and the simultaneous equality of Chapter 14.

## Area before radius

To follow an individual orbital, measure the cap extending from a pole to polar angle $\theta$. Its fraction of the whole area is $q=(1-\cos\theta)/2$. The radius has canceled. Let $x=1-2q$.

For the axial $p$ orbital the density relative to uniform area is $3x^2$, with integral one over $0\le q\le1$. The accumulated excess over uniform occupancy of a cap is therefore

$$
B(q)=\int_0^q [3(1-2s)^2-1]\,ds=2q(1-q)(1-2q).
$$ {#eq-angular-cap}

The first maximum occurs when $x=1/\sqrt3$. At this same cap boundary the axial $d$ contribution vanishes, since its signed factor is $(3x^2-1)/2=B'(q)/2$. The cap holds more than its uniform share even at the point where adding another narrow strip ceases to increase the excess.

## A count for each angular order

How can the signed factor itself arise? Take two independent sets of $\ell$ binary comparisons. Use shares $q,1-q$ in the first and equal shares in the second. Count the first outcomes in the two sets as $K$ and $J$. Retain the difference $m=J-K$ and give even and odd $K$ opposite signs. After removing the common balanced weight $2^{-\ell}$ the signed sum is

$$
F_m(q)=\sum_{i=0}^{\ell}(-1)^i\binom{\ell}{i}\binom{\ell}{i+m}
q^i(1-q)^{\ell-i}.
$$ {#eq-angular-signed}

Here $-\ell\le m\le\ell$ and an impossible binomial coefficient is zero. For $\ell=2$ and $m=0$ the even count is $(1-q)^2+q^2$ and the odd count is $4q(1-q)$. Their difference is $1-6q(1-q)=(3x^2-1)/2$. At the node both counts equal $2/3$ in these units.

For general order the product rule identifies $F_0$ with the $\ell$th derivative of $q^\ell(1-q)^\ell$ divided by $\ell!$. This gives the Legendre polynomial $P_\ell(x)$. Pairing each difference with its reverse gives the normalized weights of Addendum 236,

$$
w_m=\frac{(\ell+m)!(\ell-m)!}{(\ell!)^2}|F_mF_{-m}|,\qquad
\sum_{m=-\ell}^{\ell}w_m=1.
$$ {#eq-angular-weights}

For $\ell=1$ the three terms are $2q(1-q),x^2,2q(1-q)$. Their sum is one before we assign any angle. With the cap calibration the general weights equal $4\pi |Y_{\ell m}|^2/(2\ell+1)$ in the complex spherical basis. This normalization sums over orientations at a given direction. The individual spherical harmonics have unit integral over solid angle. To resolve real combinations in a particular crystal plane we also need their relative phases.

The comparison has given us angular form with no length in it. If the probe is kept in one direction, where along that direction should we expect the next zero?

## Sources and further reading {.unnumbered}

A. Amorese and colleagues, [*Physical Review X* **11**, 011002 (2021)](https://doi.org/10.1103/PhysRevX.11.011002), Figures 2–4, give the spectra, fitted weights and experimental geometry. [Addendum 219](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-219-what-does-the-magic-angle-count.md), §219.6, and [Addendum 236](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-236-the-angular-form-of-an-atomic-orbital.md), §§236.2–9, give the angular bound, the finite normalization proof and the identification with the [spherical harmonics](https://dlmf.nist.gov/14.30).
