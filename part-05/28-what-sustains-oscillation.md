# What Sustains Oscillation? {#sec-oscillation-harmonic}

Two carts joined by a spring pass through their equilibrium separation. I start a clock. When the carts next pass through that separation, have I counted one oscillation?

If they were moving apart at the first crossing and together at the second, I have counted half of a symmetric oscillation. I need another distinction, the direction of passage, to count a full return by this method. Even when I have counted the returns correctly, I need a second recurring process to tell you how many seconds elapsed.

These requirements arise again when we try to infer a frequency from the shape of a well.

## A well inside a well

Put eight sites in a line. Write $1$ for an active site and $0$ for an inactive one. Each may be inactive or active. No two neighbors can be active together. Give each active site two distinguishable forms and the inactive site one. Suppose I want the number of arrangements with $k$ active sites.

For a line of $N$ sites, take the ordered active positions and subtract $0,1,\ldots,k-1$ from them in succession. This removes the compulsory gaps. We now have an unrestricted choice of $k$ distinct positions among $N-k+1$. We can restore the gaps uniquely. With $b$ forms per active site, the finer count is

$$
M(N,k)=b^k\binom{N-k+1}{k}.
$$ {#eq-osc-fine-count}

Now make two blocks of four. For each block count together all arrangements that agree on the left endpoint, the number active and the right endpoint. One active site in either of the two middle positions gives the same report $(0,1,0)$. For one active site there are three reports in all. For two active sites there are also three, since the three patterns $1010,1001,0101$ have different endpoints. Including the empty block gives seven reports.

The parent counts each compatible pair of reports once. Can we discard the endpoints? The blocks $0001$ and $1000$ agree on their active count. Only the second can precede a block beginning with $1$.

## Which multiplicity does the parent count?

Of the seven reports, three have the contacting endpoint active. Thus $7^2-3^2=40$ pairs are admitted. To sort them by total occupancy, give the reports with zero, one and two active sites weights $1,t,t^2$ respectively. The inventory for one block is $1+3t+3t^2$. Its part with the contacting end active is $t+2t^2$. Square the first polynomial and subtract the square of the second. The coefficient of $t^k$ gives the middle column.

| Active sites | Compatible pairs of reports | Finer arrangements at $b=2$ |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 6 | 16 |
| 2 | 14 | 84 |
| 3 | 14 | 160 |
| 4 | 5 | 80 |
| Total | 40 | 341 |

At the finer resolution the maximum occurs at three. For the parent, two and three are tied. All five occupancy values are possible in both comparisons. The difference in shape comes from what was replaced when the block became one report.

## Spacing without a clock

For any positive counts $W_j$, equal increments in $S_j=\ln W_j$ require and suffice for a constant multiplicative ratio,

$$
S_{j+1}-S_j=\Delta\quad\Longleftrightarrow\quad W_{j+1}/W_j=e^\Delta.
$$ {#eq-osc-ladder}

Choose one allowed active pattern at each $k$ and keep only the choice of form at each active site. The multiplicity is $2^k$. Each step increases its logarithm by $\ln2$. Count all patterns at each $k$ instead and we obtain

$$
\ln M(N,k)=k\ln b+\ln\binom{N-k+1}{k}.
$$ {#eq-osc-occupancy-ladder}

The spacings in the last column of the table are now unequal. Neither calculation has assigned any duration to a step.

Suppose a separate record shows that one directed return spans four ticks of a reference. In one calibration there are eight ticks per second, in another twelve. The same record gives two or three returns per second respectively. Both preserve the spacing $\ln2$ of the chosen patterns. Comparing the reference to a common clock would settle the frequency. If we change only the units on one clock while retaining its physical calibration, both accounts must of course agree after conversion.

## What the spring contributes

For the carts let $\xi$ measure separation relative to a stable equilibrium $x_0$. A smooth potential with positive curvature there has the expansion

$$
U(x_0+\xi)=U(x_0)+\tfrac12 k_s\xi^2+O(\xi^3),\qquad k_s=U''(x_0)>0.
$$ {#eq-osc-potential}

The two carts respond to opposite forces. Subtracting their accelerations introduces the factor $1/m_1+1/m_2$. Write its reciprocal as the reduced mass $m$. In the linear, conservative approximation,

$$
m\ddot\xi+k_s\xi=0,\qquad \omega_0=\sqrt{k_s/m}.
$$ {#eq-osc-frequency}

For the masses of Chapter 27, $m=2/3$ kilogram. A spring of stiffness six newtons per meter would give three radians per second, or $3/(2\pi)$ full returns per second. Here the force, mass and displacement calibrations have already supplied the clock unit.

In a thermal comparison a compatible count can supply a potential of mean force through $U=-k_BT\ln\Theta+\text{constant}$ at uniform spatial resolution. This supplies a curvature given a smooth profile and a displacement scale. The inertial response and the conditions for negligible damping still require physical measurements.

## A return with a cost

Add a linear resistance $\zeta>0$ and a drive $F_d$ to the relative motion,

$$
m\ddot\xi+\zeta\dot\xi+k_s\xi=F_d(t).
$$ {#eq-osc-damping}

Multiply by $\dot\xi$ and integrate through a period in which both separation and relative velocity return. The changes in kinetic and potential energy cancel over the period. The drive supplies precisely $\int\zeta\dot\xi^2\,dt$ in this model.

One could record the same sinusoidal motion in the conservative case and in a driven case that replaces the dissipated work at each instant. The power measurement distinguishes them. In R²D the symmetric background can sustain reciprocal returns with zero net directed output. The driven comparison adds a directed exchange that the return of the coordinate has concealed.

What must a representation of mechanical recurrence preserve if we want to follow position and momentum together?

## Sources and further reading {.unnumbered}

[Addendum 121](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-121-nested-wells-compatibility-and-harmonic-structure.md), §§121.5–7, gives the nested well. [Addendum 224](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-224-what-makes-a-return-a-clock.md), §§224.1–4, and [Addendum 225](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-225-what-counts-the-returns.md), §§225.1–4, distinguish calibration and retention of the return count. The spring and drive examples use the stated ideal mechanical response laws.
