# Cosmology and the Capacity of an Area {#sec-cosmology}

If the cosmological area stayed fixed, what distinction required for the next replacement would become impossible?

I find it useful to put four marks on a sheet of paper and forbid myself a fifth. I will let the background double after each renewal. When will I run out of marks?

## A doubling that leaves four marks sufficient

At cut $t$ take all cases $(s,i,j,w)$ with three binary entries and a word $w$ of $t$ binary digits. The first label is $(s,i)$. For each value there are two choices of $j$ and $2^t$ words, giving $b_t=2^{t+1}$ cases. In this model the common number of cases per first label is the background count.

Suppose a second reading must tell whether $s$ and $i$ disagree. Give it just two possible instruments. One reads $(i,j)$. The other reads the disagreement $d=s\oplus i$, where $\oplus$ is addition modulo two. The first fails because changing $s$ alone changes the answer. The second succeeds and groups $2b_t$ cases under each of its two answers. Admitting the joint reading $(d,j)$ would change the required grouping.

To restore four first labels, supply one fresh binary choice $u$ per case and write

$$
((s,i,j,w),u)\longmapsto(s\oplus i,u,j,wi).
$$ {#eq-cosmo-renewal}

The notation $wi$ means append $i$ to the word. Its last digit recovers $i$. The first entry then recovers $s$, and the remaining entries recover the rest of the input. Every new case occurs exactly once. Each first label now has $b_{t+1}=2b_t$ cases.

At the renewed boundary let the four marks on my paper stand for the four values of $(i,j)$. Together with the present first label they give $(s,i,j)$. From this triple and any future sequence of supplied choices we can calculate every subsequent triple. The next triple is $(s\oplus i,u,j)$, independent of the word. Repeating that calculation proves the claim at any finite distance ahead.

The word can keep growing. For this family of tests the four marks suffice indefinitely alongside the renewed first label.

## A single requirement that changes the answer

Start from three zeros and an empty word. Supply any opening $p$ of $m$ digits, then its parity bit, then zero. The final triple is always $(0,0,0)$. The retained word consists of a leading zero, the opening and its parity bit. All $2^m$ openings give exactly the same history of background sizes.

Now require a proposed ending of length $m$ to match the opening digit by digit with opposite marks. There is just one accepting ending per opening. For example $01$ accepts $10$, while $00$ accepts $11$. The test asks for a single yes or no, yet its answer for *all possible endings* distinguishes every opening. Any two different openings disagree on the ending complementary to the first.

Cover the retained word and any earlier readings that separate the openings. If the spatial report must now preserve this distinction, the shell needs at least $2^m$ different reports. Suppose it offers $n$ positions of fixed area $\sigma$ each.

| Report made on the shell | Number available | Least area | First failure with four positions |
|:---|---:|---:|---:|
| Select one position | $n$ | $\sigma 2^m$ | $m=3$ |
| Assign either mark at every position, all combinations admitted | $2^n$ | $\sigma m$ | $m=5$ |

These bounds are attained by assigning each opening a separate position or by writing out its digits. If other readings can separate some of the openings, only those giving identical other readings have to be distinguished here.

The general condition for growth is now quite specific. The number of required answers to future comparisons, conditional on all remaining records, must eventually exceed the capacity of every bounded area. The enclosure has to require that the particular distinction survive.

## How large a universe does the count imply?

For a given comoving shell in an isotropic geometry the area is proportional to $a^2$. With the same ruler in both readings,

$$
\frac{a_2}{a_1}=\sqrt{\frac{\mathcal A_2}{\mathcal A_1}}.
$$ {#eq-cosmo-area}

If the shell occupies the minimum permitted area at each cut, increasing $m$ by one gives a scale ratio $\sqrt2$ in the first model and $\sqrt{(m+1)/m}$ in the second. In both models the background doubles. The index $m$ counts supplied digits. Neither ratio tells us how much time has elapsed.

For a fixed radial comoving interval $\chi$, the proper separation on a constant cosmic time slice and the Hubble rate are

$$
d(t)=a(t)\chi,\qquad H(t)=\frac{\dot a(t)}{a(t)}.
$$ {#eq-cosmo-scale}

For comoving emission and reception in the homogeneous isotropic metric, successive wave crests span the same comoving distance. Comparing their intervals at the endpoints gives

$$
1+z=\frac{a(t_o)}{a(t_e)}=\frac{f_e}{f_o}.
$$ {#eq-cosmo-redshift}

A background frequency $\widehat f_\Phi$ scaling as $a^{-1}$ and a corresponding length $\widehat L_\Phi=c/\widehat f_\Phi$ then satisfy

$$
H=-\frac{d\ln\widehat f_\Phi}{dt}=\frac{d\ln\widehat L_\Phi}{dt}.
$$ {#eq-cosmo-background}

A prediction for the rate needs dynamics. In the Einstein metric comparison, with mass-equivalent density $\rho$, curvature parameter $K$ and cosmological constant $\Lambda$, the expansion equation is

$$
H^2=\frac{8\pi G_N}{3}\rho-\frac{Kc^2}{a^2}+\frac{\Lambda c^2}{3}.
$$ {#eq-cosmo-friedmann}

The R²D question is which correspondence the cosmological enclosure must keep available through expansion. A proposed identification must give the capacity of the same shell at fixed resolution, the other records available and the recurrence that supplies a clock. Assigning a measured area to a given multiplicity is only the first of these steps.

## Sources and further reading {.unnumbered}

[Addendum 231](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-231-when-must-the-background-increase.md), §§231.2–6, gives the restricted renewal. [Addendum 232](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-232-what-must-a-fixed-area-distinguish.md), §§232.3–10, proves the capacity results and the shell comparison. For the metric relations see D. W. Hogg, [*Distance Measures in Cosmology*](https://arxiv.org/abs/astro-ph/9905116), and S. M. Carroll, [*Lecture Notes on General Relativity*](https://arxiv.org/abs/gr-qc/9712019), Chapter 8.
