# Blackbody Radiation {#sec-blackbody}

Select a narrow frequency band in the radiation leaving a small opening in a hot cavity. Double the absolute temperature of the cavity. Keep the same aperture, the same band and the same direction of observation. By what factor should the radiance increase?

A measurement of total radiant power will suggest sixteen. A low-frequency measurement can give a factor close to two. At a sufficiently high frequency we can obtain a factor much larger than sixteen. To bring the three measurements into agreement we have to separate what the cavity admits from how its possibilities are occupied.

## The same class occupied again

At a selected positive frequency $f$, allow a class to be occupied $m$ times for any nonnegative integer $m$. Give successive occupancies a constant weight ratio $q$, with $0<q<1$. The finite sum through $m=M$ is $(1-q^{M+1})/(1-q)$. Taking the convergent limit and using the repeatable comparison of Chapter 21 gives

$$
Z=\sum_{m=0}^{\infty}q^m=\frac{1}{1-q},\qquad
\bar m=q\frac{d\ln Z}{dq}=\frac{q}{1-q}.
$$ {#eq-blackbody-geometric}

Here is the physical assignment. Equilibrium cavity radiation can exchange occupancy with the walls. With no independent constraint on its number, its chemical potential is zero. Planck’s calibration gives an excitation energy $hf$ per unit of occupancy. The corresponding thermal asymmetry is $-hf/(k_BT)$, so that $q=\exp[-hf/(k_BT)]$. The mean occupation and the mean energy above the unexcited level are

$$
\bar m_f=\frac{1}{e^{hf/(k_BT)}-1},\qquad
\bar E_f=\frac{hf}{e^{hf/(k_BT)}-1}.
$$ {#eq-blackbody-mode-energy}

R²D reads the exponent as a comparison of recurrence scales. Express the thermal background in frequency units, $f_T=k_BT/h$. Here $k_B$ is Boltzmann’s constant, $h$ is Planck’s constant and $T$ is absolute temperature. The ratio $x=f/f_T$ can change because the temperature changes even if the spectrometer remains fixed. At small $x$ the leading term of $e^x-1$ is $x$, giving $\bar E_f\simeq k_BT$. At large $x$ the same class is still admitted and its mean occupancy falls approximately as $e^{-x}$.

Suppose I had assigned the same ratio $q$ to a class that could be occupied only once. It would give $q/(1+q)$ and approach one half as $f/f_T$ approaches zero. The mean excitation energy would then approach $hf/2$ in that limit relative to the thermal scale. The choice of the denominator in a radiation formula has an experimental consequence. It specifies what the enclosing comparison permits us to do again.

## From one recurrence to a spectrum

Take a cubical cavity of side $L$ with periodic comparison rules. In cycles per unit length the spacing of the allowed components along each axis is $1/L$. A shell of radius $f/c$ and thickness $df/c$ therefore contains approximately $4\pi L^3 f^2\,df/c^3$ grid points. Here $c$ is the calibrated speed of propagation. The approximation becomes a density in the large-volume limit. At fixed finite volume we should count the actual points in a band.

For each propagation direction we count two independently occupiable transverse electromagnetic responses. This physical assignment doubles the count. Dividing by $L^3$ and multiplying by the mean excitation energy gives the energy per volume per hertz,

$$
u_f(T)=\frac{8\pi hf^3}{c^3}\frac{1}{e^{hf/(k_BT)}-1}.
$$ {#eq-blackbody-planck}

Consider what the opening in the wall receives. Let $B_f$ be the isotropic spectral radiance, measured per projected area per solid angle per unit frequency. The energy density receives contributions from the full directional sphere. An outward flux $F_f$ through the opening receives only the outward hemisphere, and an oblique contribution is reduced by the cosine of its angle to the normal. Thus

$$
c u_f=4\pi B_f,\qquad
F_f=B_f\int_0^{\pi/2}2\pi\sin\theta\cos\theta\,d\theta
=\pi B_f=\frac c4u_f.
$$ {#eq-blackbody-projection}

The ratio of four is already present in the two ways of counting directions. One counts the complete shell. The other counts its one-sided projection. In the radiance itself the factors leave $B_f=2hf^3/[c^2(e^x-1)]$. The two counts of transverse response remain.

## A test at fixed frequency

When we double $T$ we halve $x$. At a fixed frequency the ratio of the two radiances is $(e^x-1)/(e^{x/2}-1)=1+e^{x/2}$. The examples below use the original temperature in defining $x$.

| Original $x$ | Original mean occupancy | Mean occupancy at $2T$ | Radiance ratio |
|---:|---:|---:|---:|
| $2\ln 2$ | $1/3$ | $1$ | $3$ |
| $2\ln 4$ | $1/15$ | $1/3$ | $5$ |
| $2\ln 16$ | $1/255$ | $1/15$ | $17$ |

These are predictions for a frequency or the narrow-band limit. A broad detector averages over its response. Its calibration belongs in the comparison.

Integrate over all positive frequencies instead. Substitution of $x$ gives a fourth power of temperature. The remaining integral is $\int_0^\infty x^3/(e^x-1)\,dx$. Expanding the reciprocal in positive terms $e^{-nx}$ and integrating gives $6\sum_{n\ge1}n^{-4}=\pi^4/15$. Consequently

$$
u(T)=\frac{8\pi^5 k_B^4}{15h^3c^3}T^4,\qquad
F(T)=\frac c4u(T).
$$ {#eq-blackbody-integrated}

One factor of $\pi$ in the total flux came from projecting the directional shell. The other four powers enter through a cyclic sum. For example, the variance of $t^2$ on one unit period $[-1/2,1/2]$ is $1/180$. Its nonconstant Fourier coefficients are $(-1)^n/(2\pi^2n^2)$. Equating that variance to the sum of the squared coefficients gives precisely $\sum_{n\ge1}n^{-4}=\pi^4/90$. Writing $h=2\pi\hbar$ redistributes the factors without adding a comparison.

We can now double the temperature and obtain the factor sixteen while particular bands respond quite differently. The recurrence class can survive the change, its occupancy can change, and a detector can merge the effects across classes. To know how much of that distinction remains in a recorded pulse we must specify the detector.

## Sources and further reading {.unnumbered}

[Canon, Part III](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-iii.md), §§4.5–14 and 4.23–27, gives the physical calibration and the two relative limits. [Addendum 199](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-199-what-does-pi-count-in-physics.md), §§199.7–8, derives the directional and cyclic comparisons, including the finite precursor to the variance calculation.
