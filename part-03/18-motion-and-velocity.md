# Motion and Velocity {#sec-motion-velocity}

A sealed container of gas passes my laboratory. An instrument inside the container compares molecular passages in two opposed directions. An instrument in the laboratory compares the same passages with a different reference. Must a change in the number classified as forward indicate a change in the temperature of the gas?

Before measuring a velocity, specify the two things being compared. There is a choice even in the word *forward*.

## Moving the reference

Take a deliberately small set of ordered readings, $-2,-1,0,1,2$. Call those above the reference positive, those below negative and record ties separately. Move only the reference.

| Reference | Positive | Negative | Ties | Excess of positive over negative |
|---:|---:|---:|---:|---:|
| $0$ | 2 | 2 | 1 | 0 |
| $-1.5$ | 4 | 1 | 0 | 3 |
| $-3$ | 5 | 0 | 0 | 5 |

The local inventory is identical down to the last reading. The enclosing comparison, which includes the reference, has changed. This construction can represent a shift of origin on an ordered scale. It makes no assumption about the distribution of velocities in the actual gas.

For ordered readings $\ell_a,\ell_b$ define $d_{ab}=\ell_a-\ell_b$. Exchanging the terms reverses the sign,

$$
s_{ab}=\operatorname{sgn}(d_{ab}),\qquad s_{ba}=-s_{ab}.
$$ {#eq-motion-sign}

If I reverse the orientation throughout, the two untied counts $N_+,N_-$ exchange places. Two useful quantities have opposite behavior under this exchange,

$$
N_{\mathrm{even}}=N_++N_-,\qquad N_{\mathrm{odd}}=N_+-N_-.
$$ {#eq-even-odd}

The first is unchanged and the second reverses. In the first row of the table four comparisons survive the exclusion of the tie, although the directional excess vanishes. The same distinction will matter in an oscillator. A zero signed displacement can accompany many complete excursions.

## What can be recovered from rank?

When at least one comparison is untied, the normalized excess is

$$
w=\frac{N_+-N_-}{N_++N_-},\qquad -1\le w\le1.
$$ {#eq-motion-rank}

The three rows give $0$, $3/5$ and $1$. The last value means that every comparison has the same direction. Shift the reference farther still and the reading stays at one. Can we use that endpoint to infer a limiting speed?

Compare the largest member of $(0,1,2,3,4)$ with its four companions. Do so again with $(0,1,2,3,100)$. The excess is one in both normalized comparisons. The largest step between neighbors has increased from one to 97. A complete ordering can preserve every rank and relinquish every interval.

If we know a background distribution independently, there is another route. For a continuous strictly increasing cumulative fraction $F_\Phi$ of reference readings below a test value $u$, without ties, the population excess is $2F_\Phi(u)-1$. We can invert the relation on its range. A finite set of peers would instead give an interval of possible positions between neighbors. In either case the conversion uses the distribution supplied by the reference.

## One passage

I put two marks on a rail and count the beats between successive crossings. To divide an interval by a count of beats I need to know the crossings belong to *one passage*. Two unrelated detections, each quite accurately timed, can fail this requirement. This is the pairing problem of Chapter 15.

Suppose an identifiable passage covers a signed interval of six marks in four beats. The ratio $u=\Delta\ell/N^\Phi$ is $3/2$. In a uniform linear calibration,

$$
\frac{\Delta x}{\Delta t}=L_\Phi f_\Phi\frac{\Delta\ell}{N^\Phi}.
$$ {#eq-spatial-recurrence}

If marks are two millimeters apart and the reference runs at ten beats per second, the mean velocity is 30 millimeters per second. Double the spacing and halve the frequency. The velocity stays fixed while the measured length and duration both double. We could recover neither calibration separately from the velocity alone.

More generally a dimensionless velocity reading $u$ in these units gives

$$
v=v_\Phi u,\qquad v_\Phi=L_\Phi f_\Phi.
$$ {#eq-velocity-read}

Here $u$ can exceed one. To have a bounded propagation class the enclosure must constrain the admissible pairings of interval and beat. For instance, require that at most one mark can be passed per beat in either direction. Then $|\Delta\ell|\le N^\Phi$. The one-sided limiting case requires a complete advance on every beat in the same direction. Unanimity of the comparisons that happened to register would be insufficient if any beats had passed without an advance.

R²D proposes a physical comparison of this kind at the propagation limit. Its speed requires a common calibration across references. We will examine that requirement again in Chapters 41 and 47. For the container of gas we can already distinguish changes in internal preparation from changes in the motion read by a particular observer. Which of those changes would a measurement of energy preserve?

## Sources and further reading {.unnumbered}

[Addendum 163](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-163-the-ruler-and-the-clock-across-the-horizons.md) develops the ruler and clock comparison. [Addendum 197](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-197-what-counts-as-one-event.md) examines which orders are jointly admissible under changes of reference. [Addendum 201](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-201-geometry-matter-and-motion.md) treats the loss of identity in recovering a landscape from its readings. The five entries and rail are constructed examples.
