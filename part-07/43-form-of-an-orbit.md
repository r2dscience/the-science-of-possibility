# The Form of an Orbit {#sec-orbital-mechanics}

Give four positions on a dial four, ten, sixteen and ten marks. I have forty marks in all. Now put eighty labels at each position, dividing them equally among its marks. How much of the dial do the labels effectively occupy?

| Position | Marks | Labels per mark | Ordered pairs at the same mark |
|:---|---:|---:|---:|
| First | 4 | 20 | 1,600 |
| Second | 10 | 8 | 640 |
| Third | 16 | 5 | 400 |
| Fourth | 10 | 8 | 640 |

There are 3,280 agreements in $320^2$ ordered pairs. As in the muscle comparison of Chapter 23, take the reciprocal agreement fraction as the effective number of occupied marks. Dividing by forty gives

$$
\beta_4=\frac{320^2}{40\cdot3280}=\frac{32}{41}.
$$ {#eq-orbit-four}

If I asked only whether the positions agreed I would get an effective fraction of one. The forty marks preserve a comparison that the four positions have lost.

## Which clock belongs to an ellipse?

The four numbers were chosen for a reason. Draw an ellipse with semiaxes ten and eight. Its eccentricity is $3/5$. Project the four quarter turns of the auxiliary circle onto the ellipse, beginning at the point nearest the selected focus. Their distances from that focus are four, ten, sixteen and ten. What justifies using these distances as weights on a clock?

For semiaxes $a,b$, set $j=b/a=\sqrt{1-e^2}$. Let $E$ be the angle on the auxiliary circle, measured from periapsis, and put $w=1-e\cos E$. The focus coordinates are $x=a(\cos E-e)$, $y=b\sin E$, with distance $aw$. The determinant $xy'-yx'=abw$ measures twice the swept area per unit $E$. Dividing the same determinant by the squared distance gives the change in angle $\theta$ about the focus. In fractions of a full turn,

$$
dP=\frac{dE}{2\pi},\quad dG=\frac{d\theta}{2\pi}=\frac{j}{w}\,dP,\quad
\frac{d\mathcal A_{\mathrm{swept}}}{\pi ab}=w\,dP.
$$ {#eq-orbit-comparisons}

![An ellipse with semiaxes ten and eight. The red point is the focus. Equal steps in phase give the four distances on the left. Equal times under the area rule give the four sectors on the right.](figures/ellipse.png)

No elapsed time occurs in these relations. Now let an independent clock assign a fraction $dU=dt/T=h\,dP$ to a passage, where $T$ is the period, $h>0$ is continuous and its integral against $P$ is one.

In a small interval with phase fraction $P_i$ and clock fraction $U_i$, dividing the labels uniformly among the clock marks gives agreement proportional to $P_i^2/U_i$. Summing and refining, the reciprocal total and the normalized distribution of agreements become

$$
\beta=\left(\int\frac{dP}{h}\right)^{-1},\qquad dG^*=\frac{\beta}{h}\,dP.
$$ {#eq-orbit-agreement}

Require this agreement reading to reproduce the angle at the focus. Then $h=(\beta/j)w$. Since $w$ and $h$ both integrate to one, $\beta=j$ and $h=w$. Conversely that clock gives precisely the angular agreement we required. It measures equal times for equal swept areas.

For our ellipse the limiting fraction is $4/5$. Why did the first count fall below it? We sampled four points. At $m$ equally spaced phases starting at periapsis the comparison is the reciprocal mean of $1/w$. Those sums converge to the integral above with $h=w$. For our four points the mean is $(5/2+1+5/8+1)/4=41/32$. If we had instead measured the integrated clock shares of four *intervals*, Cauchy–Schwarz gives $\sum_i P_i^2/U_i\le\int dP/w$. Those fractions approach $4/5$ from above. The two instruments agree in the limit.

There is a useful parallel with muscle. For equal clock cells of counts $k_i$, give each ordered pair of cells two comparisons, the square of the sum and the square of the difference of their counts. Summing over $M$ cells gives $2M\sum k_i^2\pm2(\sum k_i)^2$. Their shares of the combined total are $(1\pm\beta)/2$, with $\beta=(\sum k_i)^2/(M\sum k_i^2)$. In the limit our ellipse gives nine tenths and one tenth. We have calculated two contributions to a single orbital form. We still have only the orbital measurement. To learn how that form is sustained we need a comparison outside it.

## What Kepler already gives us

Retain the elliptical form and the equal-area clock. Write $p=a(1-e^2)$. Then

$$
r(\theta)=\frac{p}{1+e\cos\theta},\qquad
\frac{d\mathcal A_{\mathrm{swept}}}{dt}=\frac12r^2\dot\theta=\frac{\pi ab}{T}.
$$ {#eq-orbit-kepler}

Put $J=r^2\dot\theta$. Its constancy makes the transverse acceleration vanish. With $u=1/r$ and primes now denoting derivatives in $\theta$, $\dot r=-Ju'$ and $\ddot r=-J^2u^2u''$. The ellipse gives $u''+u=1/p$. The radial acceleration is therefore

$$
a_r=\ddot r-r\dot\theta^2=-J^2u^2(u''+u)
=-\frac{\mu_G}{r^2},\qquad \mu_G=\frac{J^2}{p}=\frac{4\pi^2a^3}{T^2}.
$$ {#eq-orbit-acceleration}

Kepler's third law gives a common $\mu_G$ for the specified family. The isolated two-body mass calibration is $\mu_G=G_N(M+m)$. In that family

$$
f_{\mathrm{orb}}=\frac1{2\pi}\sqrt{\frac{\mu_G}{a^3}}.
$$ {#eq-orbit-frequency}

An inverse-square acceleration was already implicit in the form and the clock. In R²D, assigning primitive organizing agency to the inferred force on the strength of this calculation would be the EP inference of Chapter 20. The clock comparison used a marked ellipse and a specific identification of agreements. These are the physical premises to examine.

## What returned?

I can start a clock at one periapsis and stop it at the next. The radial excursion has closed. If the unwrapped azimuth advanced by $2\pi+\delta$, the direction of periapsis changed by $\delta$. A clock set to count full turns would mark a different passage. In the ideal ellipse the two completions coincide, making the distinction easy to miss.

A return of the radial mark gives us one useful occurrence. To find what changed in the gravitational relationship over that return we have to put a mark somewhere else. For the Moon we can put it on Earth.

## Sources and further reading {.unnumbered}

[Addendum 209](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-209-recursive-orbital-replacement-and-the-hopf-fibration.md) supplies the marked ellipse. [Addendum 215](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-215-the-form-of-an-orbit.md), §§215.1–6 and 215.10–14, derives the agreement clock and distinguishes the return of an excursion from that of its orientation. [Addendum 210](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-210-what-closes-at-perihelion.md) and [Addendum 212](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-212-mercury-between-perihelia.md) treat the perihelion comparison.
