# When the Moon Returns {#sec-moon-returns}

I put a mark on Earth and wait for the Moon to cross the meridian above it again. I can also wait for the Moon to come back to perigee. To count a return to the same phase I need a third body. I have to mark the Sun.

Suppose I cover every distance in the record. During one synodic month the Moon gains one revolution relative to the Sun. Subtract their respective angular advances from the same rotation of Earth. There is one fewer terrestrial turn relative to the Moon than relative to the Sun. With a mean of about 29.53 solar days per phase cycle we have about 28.53 lunar days. What changes if Earth turns more slowly over successive months?

That is one comparison for which the terrestrial mark is indispensable. An observation made only at successive perigees answers a different question.

## Did the orbit simply get larger?

In a lunar laser ranging solution published in 2016, J. G. Williams, D. H. Boggs and J. T. Ratcliff reported secular increases of 30.4 millimeters per year in the mean perigee distance and 46.2 in the apogee distance. The unequal increases might appear to settle the question. Double four and sixteen. The increases differ by twelve, yet the ratio stays the same.

Write $r_p=a(1-e)$ and $r_a=a(1+e)$. To separate scale from form, differentiate the sum and difference,

$$
\dot a=\frac{\dot r_a+\dot r_p}{2},\qquad
a\dot e=\frac{\dot r_a-\dot r_p}{2}-e\dot a.
$$ {#eq-lunar-form}

The half difference is 7.9 millimeters per year. At a mean eccentricity of 0.0549, enlargement alone contributes about 2.1. The remainder, about 5.8 millimeters per year, measures a change of form in units of length. The same solution gave $\dot a=38.30\pm0.09$ millimeters per year and $\dot e=(1.50\pm0.10)\times10^{-11}$ per year. The calculation with the rounded end rates is a check on that solution.

In the elliptical comparison of Chapter 43, $\beta=\sqrt{1-e^2}$ changes at rate $-e\dot e/\beta$. Measuring the two orbital ends has told us something about the division of an area. Can it tell us which terrestrial tides participated in the change?

## Where the radial mark belongs

Take four contributions from the tidal model of H. Daher and colleagues. The two rows distinguish semidiurnal and diurnal tides. A second classification records an extra radial contribution to the orbital argument.

| Order $m$ | Plain, $r=0$ | Additional radial mark, $r=1$ |
|:---|:---:|:---:|
| Semidiurnal, 2 | $M_2$ with weight $u$ | $N_2$ with weight $v$ |
| Diurnal, 1 | $O_1$ with weight $w$ | $Q_1$ with weight $z$ |

For this calculation define the weight $t_{m,r}$ by dividing that term's contribution to $\dot a$ by $2+r$. Hold the physical state and all other terms fixed. Write

$$
X=2(u+v+w+z),\qquad Y=v+z,\qquad Z=-2(u+v)-w-z.
$$ {#eq-tidal-margins}

The four selected contributions to the rates of change of semimajor axis, eccentricity and terrestrial spin angular speed sum, respectively, to

$$
A=X+Y,\qquad E=K[\beta(X+Y)-X],\qquad B=HZ.
$$ {#eq-tidal-responses}

The coefficient $K$ converts a distance rate into an eccentricity rate and $H$ converts a distance rate into a rate of change of Earth's spin angular speed. Both are fixed and nonzero at the chosen state. Here $\beta=\sqrt{1-e^2}$ is the fraction for a complete traversal. This is where the physical model enters. The individual multipliers of each weight are $2+r$, $K[(2+r)\beta-2]$ and $-Hm$. Summing gives the displayed relations. Conversely $X=\beta A-E/K$, $Y=A-X$ and $Z=B/H$.

![Move weight from the two off-diagonal cells to the diagonal. Both tidal orders and both radial totals keep their sums.](figures/partners.png)

The grand total of the weights is $X/2$, the first row totals $-Z-X/2$ and the second column totals $Y$. We have recovered precisely the margins of Chapter 15. Every allowed exchange $(u,v,w,z)\mapsto(u+k,v-k,w-k,z+k)$ preserves all three rates. Here are two divisions of the contributions to $\dot a$, in millimeters per year, with $k=0.5$ in the same units.

| Term | Published model | Constructed exchange |
|:---|---:|---:|
| $M_2$ | 31.300 | 32.300 |
| $N_2$ | 2.230 | 0.730 |
| $O_1$ | 4.980 | 3.980 |
| $Q_1$ | 0.283 | 1.783 |
| Sum | 38.793 | 38.793 |

The first column uses four rounded terms from a model separate from the ranging solution above. The second is an alternative under the stated linear comparisons. An independent constraint on the tidal responses could exclude it.

## Which heat would we measure?

I can measure heat in a muscle even when the muscle is held at fixed length. To identify shortening heat I must separate the relevant contribution. A similar problem arises here.

In this tidal calibration the power dissipated in Earth by a selected term is $P_{m,r}=[mf-(2+r)g]t_{m,r}$, with $g=G_NM_EM_M/(2a^2)>0$ for terrestrial and lunar masses $M_E,M_M$, and $f$ a common spin-dependent coefficient. The total is $-fZ-gA$. Measuring it perfectly would leave the exchange invisible. Keep the two orders separate and the changes are

$$
\Delta P_2=gk,\qquad\Delta P_1=-gk,\qquad\Delta P=0.
$$ {#eq-tidal-dissipation}

Either subtotal fixes $k$. We would have to isolate those particular constituents and include the uncertainty of that separation. Even a zero in an angular response requires care. In the monthly term of the same tidal theory the factor $P_2(\cos\varepsilon)$ of Chapter 14 vanishes at the magic angle, while the fortnightly factor $\sin^2\varepsilon$ survives. In the angular factor, $\varepsilon$ is the obliquity of Earth relative to the ecliptic and $P_2$ denotes the Legendre polynomial. In the preceding heat comparison the subscript on $P$ indicated tidal order. A zero in one term cannot establish balance of the whole.

Across lunar returns we can follow the changing correspondence among terrestrial rotation, radial excursion and revolution. We can read a transfer of angular momentum and dissipation of energy. To identify the gravitational counterpart of ATP regeneration I would have to show how the capacity expended in that transfer is renewed. The next perigee alone cannot tell me. Nor have we identified either the eccentricity change or the heat as the closure asymmetry of Postulate 4.

## Sources and further reading {.unnumbered}

[Addendum 218](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-218-when-the-moon-returns.md), §§218.1–3 and 218.8–13, derives the comparison and the thermal test. [Addendum 219](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-219-what-does-the-magic-angle-count.md), §219.8, treats the two angular factors. See [NASA's mean lunar elements](https://eclipse.gsfc.nasa.gov/SEhelp/moonorbit.html), [Williams, Boggs and Ratcliff (2016)](https://www.hou.usra.edu/meetings/lpsc2016/pdf/1096.pdf), second solution, and [Daher et al. (2021)](https://doi.org/10.1029/2021JE006875), equations 15–34 and Table 6.
