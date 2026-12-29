# Electromagnetism {#sec-electromagnetism}

Five receivers are equally spaced around a ring. At one instant the first gives a different reading from the other four. A moment later the second gives that reading, then the third. After five intervals every receiver has returned to its original state.

I can follow the difference all the way around the ring. What have I established about the identity of anything that made the trip?

## The count before the motion

Give each region two binary sites. Call $01$ and $10$ class 1, and $11$ class 2. Require exactly one region of class 2 and four of class 1. This is an enclosing condition. At each of five positions for the exceptional region, the other four regions admit $2^4$ arrangements. There are 80 complete records.

Look at just one region. Sixteen complete records put it in class 2. The remaining 64 put it in class 1. The native multiplicities are $W(2)=1$ and $W(1)=2$. Dividing each complete count by its native multiplicity gives the compatible completions per arrangement. The log of this comparison is the possibility coordinate of Chapter 8,

$$
P(1)=\ln 32,\qquad P(2)=\ln 16,\qquad \Delta P_{1\to2}=-\ln 2.
$$ {#eq-em-native-possibility}

Suppose the retained levels obey $R(i)=P(i)+K$ for a common constant $K$. Then $\Delta P-\Delta R$ is zero on both legs of the local exchange. A receiver can undergo a change of retained level even when this difference vanishes.

Specify a further condition. The next complete arrangement is obtained by shifting all five entries forward one position. The shift is a permutation of the 80 arrangements. At comparison step $n$ write $R_j(n)$ for the level at region $j$, with indices taken modulo five. Put $\Delta_n R_j=R_j(n+1)-R_j(n)$ and $\nabla_-R_j=R_j(n)-R_{j-1}(n)$. The choice of shift gives

$$
R_j(n+1)=R_{j-1}(n),\qquad -\Delta_nR_j=\nabla_-R_j.
$$ {#eq-em-shift}

Divide each backward difference by $\ln 2$. Two successive records then read as follows.

| Reading | Region 0 | Region 1 | Region 2 | Region 3 | Region 4 |
|:---|---:|---:|---:|---:|---:|
| Initial class | 2 | 1 | 1 | 1 | 1 |
| Difference | $-1$ | $1$ | $0$ | $0$ | $0$ |
| Next class | 1 | 2 | 1 | 1 | 1 |
| Difference | $0$ | $-1$ | $1$ | $0$ | $0$ |

The two signed differences cancel when added. They reinforce one another when squared. At every step

$$
\mathcal N=\sum_{j=0}^4(\nabla_-R_j)^2=2(\ln 2)^2.
$$ {#eq-em-positive-response}

This positive dimensionless response is compatible with zero local asymmetry. The sum specifies neither a delivered energy nor the number of completed enclosing recurrences in Postulate 4. Even a stationary arrangement would have the same $\mathcal N$. We had to specify the shift to obtain a traveling comparison.

## Source, reference and receiver

Let a source select region 0 in the first row. A receiver two regions forward sees the exceptional class after two intervals. Reverse the shift and it waits three. With no shift it waits indefinitely. The three preparations agree on the initial class of every region, the 80 possible arrangements and the local levels. A measurement of the signed correspondence between neighboring regions at successive times selects among them.

R²D proposes that the quantum background supplies the common relationship through which the source and receiver can sustain this correspondence. A direction has been selected in the example. To assign a speed we still need the spacing $L_Q$ and the clock interval $\tau_Q$. One step per interval then gives $c_Q=L_Q/\tau_Q$. To predict propagation from a source we would need a condition selecting the outgoing continuation independently of the arriving signal.

## Two comparisons of a common response

Take a locally straight propagation coordinate $x$ and a transverse vector potential with $y$ component $g_Q R$ and zero scalar potential. The constant $g_Q$ supplies the amplitude scale. Represent the negative time derivative and the spatial curl by the two specified differences,

$$
E_{y,j}=-\frac{g_Q}{\tau_Q}\Delta_nR_j,\qquad
B_{z,j}=\frac{g_Q}{L_Q}\nabla_-R_j.
$$ {#eq-em-calibration}

For this forward shift, $E_y=c_Q B_z$. For the continuum comparison let $k$ be angular wavenumber and $\omega$ angular frequency. In a smooth traveling profile $R=r_0+a\cos(kx-\omega t)$ the corresponding derivatives are in phase when $\omega=c_Q k$. Choosing the vacuum calibration $c_Q^2=1/(\epsilon_0\mu_0)$ gives equal electric and magnetic energy densities. Their sum is $u_{\mathrm{EM}}=\epsilon_0 E_y^2$, and the forward energy flux is $E_y B_z/\mu_0=c_Q u_{\mathrm{EM}}$. In Chapter 33 the isotropic comparison gave $c u/4$. A single forward direction and a full sphere give different fluxes.

The transverse axes entered when we chose a field representation. Where could its continuous orientation structure come from?

## What has to survive a change of reference?

One construction begins with reversible changes of reference forming a Hausdorff topological group. Give each mark a continuous nonnegative count $M$, zero only at the identity, with compact sublevel sets. Each nonzero mark supplies a continuously varying unit direction $\mathbf n$. At a reference $\mathbf v$ compare the complementary counts $M(1\pm\mathbf n\cdot\mathbf v)/2$.

Require separate replacement at two nonparallel references. For each contribution a pure substitute must preserve its count and the tests for its disappearance under all left and right continuations. The two references fix the total and two components of the direction. If even one joint report admits two distinct directions, Theorem 204.4 gives a four-real-coordinate representation with squared length $M$. On the unit shell the direction is the Hopf projection. In complex coordinates $z,w$ it can be written

$$
\mathbf n=\big(2\operatorname{Re}(\bar z w),\,2\operatorname{Im}(\bar z w),\,|z|^2-|w|^2\big),
\qquad |z|^2+|w|^2=1.
$$ {#eq-em-hopf}

A common phase cancels. The relative phase can still be read. This construction specifies the continuous comparison under demanding conditions. The five-region example supplies a discrete shift. Joining the two physically requires evidence of the permitted changes of reference, source coupling and receiver response. The field equations for arbitrary sources would require further structure.

We can already put one part of this question to an experiment. In a crystal, rotate the direction of a probe and ask which differences survive even when the total response stays the same.

## Sources and further reading {.unnumbered}

[Canon, Part IV](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-iv.md), Chapters 4–6, develops the shared field comparison. The ring calculation uses the five-region construction of [Addendum 149](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-149-electric-and-magnetic-reads-of-reciprocal-constraint-possibility-propagation.md). [Addendum 195](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-195-what-does-the-hopf-fibration-count.md) and [Addendum 204](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-204-when-can-the-ones-be-replaced-separately.md), especially §§204.3–4 and 204.7–13, develop the continuous projection and the separate replacement hypotheses.
