# The Form of Muscle {#sec-muscle-contraction}

I can show you the striations of a muscle. I can also show you a spectrum that resolves two orientations of part of a myosin molecule. To go from one observation to the other I have to change what I use as a reference, which differences I resolve and which I count together. Both observations tell me something about the form of a muscle.

There is a third way I would like to show you that form. I would like to measure the heat produced when the muscle shortens.

## The change we measured

In Chapter 1 I covered the force record. Here are the two readings together, with the added phosphate concentrations kept separate. The force changes are relative to each preparation’s own control. The changes in the estimated strongly bound fraction are absolute. The uncertainties are the reported standard deviations.

| Preparation | Added phosphate | Change in force | Change in fraction |
|:---|---:|---:|---:|
| Scallop | 50 mM | $-14\pm3$ percent | $+0.003\pm0.010$ |
| Rabbit psoas | 20 mM | $-40\pm6$ percent | $+0.003\pm0.010$ |

What did the spectrum leave out? It gave us an estimate of a population fraction. Even a perfect measurement of that mean would leave the distribution of *numbers attached together* unresolved. At four sites, a preparation always having two attached and one alternating equally between one and three attached both give a mean of two. The distributions have no occupied class in common.

## Force at a specified occupancy

Count the switch in the direction of actin binding and phosphate release. Let $N$ be the number of participating binary distinctions in one mechanical comparison and $k$ the number attached. If every assignment is admitted, the counts of neighboring classes have ratio $(N-k)/(k+1)$. A different rule of joint attachment could change this ratio.

In Chapter 19 we held the chemical activities fixed. Call the favorable binding contribution $B$ here, so we can vary one of those activities explicitly. This is the free energy available per switch before the mixing term for the switches. With the activities of the other participants fixed, release of one phosphate gives $B=B_*-k_BT\ln a_{\mathrm{P_i}}$. The reference $B_*$ uses unit phosphate activity. For the equilibrated binding comparison let $d$ be the displacement reference for $N$ equivalent exchanges against the common force. Assign $d/N$ to one exchange. Balancing the available energy and the energy retained gives

$$
\frac{F_{\mathrm{iso}}(k)d}{N}
=B_*-k_BT\ln a_{\mathrm{P_i}}+k_BT\ln\frac{N-k}{k+1},\qquad 0\le k<N.
$$ {#eq-muscle-binding}

Here $F_{\mathrm{iso}}(k)$ is the isometric force at which the neighboring classes balance. I can read this equation in either direction. Given the count and a mechanical calibration, I can predict a force. Given the force for each neighboring comparison at common chemistry, I could reconstruct the ratios of the counts. At four sites they are $4,3/2,2/3,1/4$. Multiplying successively from one recovers $1,4,6,4,1$.

When both classes are well populated, let $x=k/N$ and write $F$ for the corresponding equilibrium force. Replacing $(k+1)/N$ by $x$ gives the large-count approximation. Use the attached class in the numerator of the log odds so that positive chemical availability favors attachment,

$$
A_M=\ln\frac{x}{1-x}.
$$ {#eq-muscle-population}

In this two-class model the preceding balance gives

$$
A_M\simeq P_M-R_M,\qquad P_M=\frac{B}{k_BT},\qquad R_M=\frac{Fd}{Nk_BT}.
$$ {#eq-muscle-asymmetry}

The normalization itself is exact,

$$
x=\frac{1}{1+\exp(-A_M)}.
$$ {#eq-muscle-logistic}

Here $A_M$ describes the chosen biochemical comparison. Applying this model to a probe requires establishing how its spectral components represent the two classes. At fixed occupancy, $T$, $N$ and $d$, the predicted compensation for a change in phosphate activity is

$$
\frac{d\,\Delta F}{Nk_BT}=-\Delta\ln a_{\mathrm{P_i}}.
$$ {#eq-muscle-compensation}

The sign agrees with Chapter 1. Equality of the two ideal populations would allow a positive force when $B>0$. The 1999 comparison concerned the small *change* in a resolved fraction across chemical conditions. It requires no assignment of one half to that fraction.

## What turns the turbine?

In the chemical thermodynamic model, the reversible binding transition generates force against the common constraint. The ensemble can then relax against a load and shorten. ATP-supported detachment restores the availability of switches for another passage. Maintaining the ATP supply in turn requires exchange with a larger chemical system.

I can hold the length fixed and still measure force and chemical turnover. If I allow shortening at velocity $V$ against force $F$, I can measure mechanical power $FV$. I can also measure the additional heat associated with shortening after accounting for maintenance heat. In Hill’s comparison its rate is $a_HV$, so the shortening-heat coefficient $a_H$ has units of force.

Write $F_0$ for isometric force and $r$ for the representative rate of working returns in the same comparison interval. In the muscle calibration of the recurrence law of Chapter 11, $Nr$ working returns per unit time with availability $(F_0-F)d/N$ each give

$$
(F_0-F)dr=FV+a_HV.
$$ {#eq-muscle-hill}

Solving for velocity gives $V=dr(F_0-F)/(F+a_H)$. For constant $dr$ and $a_H$ this is Hill’s hyperbola. At stall both terms on the right vanish. Maintenance heat can persist. Counting ATP molecules consumed would give $r$ only with an independently established relation between the chemical and working returns.

At zero external load, let $r_0$ and $V_0$ be the corresponding positive rate and speed. We obtain $a_H/F_0=dr_0/V_0$. What could the ratio tell us about the form of the ensemble?

## The area of the difference curve

Let $p_k$ be the normalized reference weight of class $k$. Make two copies of this comparison and give every ordered pair its product weight. We can do this with the measured histogram on paper. Consecutive readings from an active muscle might be correlated.

Count pairs by the difference $s$ between their numbers attached. Extend $p$ by zero outside $0,\ldots,N$. The profile and its height at agreement are

$$
D(s)=\sum_k p_kp_{k+s},\qquad D(0)=\sum_k p_k^2.
$$ {#eq-muscle-difference}

Each pair contributes to exactly one bin, so the sum over $s$ is one. Summing $2p_kp_{k+s}\leq p_k^2+p_{k+s}^2$ gives $D(s)\leq D(0)$. Set that maximum height to one. The area in unit bins is then $1/D(0)$.

For the four-site profile $1,4,6,4,1$ divided by sixteen, the number of agreeing pairs is $1+16+36+16+1=70$ out of 256. The area relative to agreement is $128/35$. Of the 36 pairs with two attachments in each copy, just six would remain if we required agreement on *which* sites were occupied. A different meaning of agreement gives a different area.

![At four sites the diagonal counts the 70 agreeing pairs. Each parallel diagonal contributes one bar to the difference profile on the right.](figures/agreement.png)

## When could heat measure that area?

Here is the physical proposal. Assign each class an interval $d_k=dp_k$. Give the class recurrence weight $p_k$ in the unloaded comparison. This interval measures the contribution of a whole class to shortening. The $d/N$ used earlier measured a single exchange in an isometric balance. Its mean interval is then $d_{\mathrm{eff}}=\sum_kp_kd_k=dD(0)$. If $V_0=Nr_0d_{\mathrm{eff}}$, substitution in the unloaded relation gives

$$
\frac{a_H}{F_0}=\frac{1}{N\sum_kp_k^2},\qquad
N\frac{a_H}{F_0}=\sum_{s=-N}^{N}\frac{D(s)}{D(0)}.
$$ {#eq-muscle-area}

The factor $p_k$ occurs twice for two physical reasons. One concerns interval, the other recurrence. If every class contributed the uniform interval $d/N$, the same recurrence weights would predict $a_H/F_0=1$. At four unbiased sites the proposed variable intervals give $32/35$. We have a reason to measure the intervals separately.

For equally weighted binary assignments, complement the first copy. A pair with difference $s$ now has $N+s$ occupied positions among $2N$. This operation is reversible. It gives the whole profile without fitting a curve,

$$
D(s)=\frac{\binom{2N}{N+s}}{4^N},\qquad
\alpha_N=\frac{1}{ND(0)}=\frac{4^N}{N\binom{2N}{N}}.
$$ {#eq-muscle-balanced}

The central binomial coefficient is asymptotic to $4^N/\sqrt{\pi N}$ by Stirling’s formula. Thus $N\alpha_N^2$ tends to $\pi$. The area with bin spacing $1/\sqrt N$ is $\sqrt N\,\alpha_N$. Squaring that area gives the limit. Every bin in a given sum belongs to the same $N$.

| Binary sites | Calculated $\alpha_N$ | Calculated $N\alpha_N^2$ |
|---:|---:|---:|
| 4 | 0.914286 | 3.343673 |
| 10 | 0.567546 | 3.221089 |
| 100 | 0.177467 | 3.149456 |

The prediction for a family of balanced muscles satisfying the mechanical identifications is therefore

$$
\lim_{N\to\infty}N\left(\frac{a_H}{F_0}\right)^2=\pi.
$$ {#eq-muscle-pi}

## Two experiments I would do next

**Measure the form before measuring the heat.** Identify the group sharing a mechanical response independently of $a_H$. Adding equivalent groups in parallel could increase total force while leaving $N$ per group unchanged. Resolve the class weights, then test the displacement conditional on class and the recurrence weights in a separate unloaded comparison. Using a histogram collected at stall requires evidence that it carries over. A separate test of the binding interval would measure the change in force per unit change in log phosphate activity at fixed occupancy and compare its magnitude with $Nk_BT/d$. Measure the slope of shortening heat against distance after removing maintenance heat under matched conditions. Compare the independently measured $a_H/F_0$ with the finite prediction, including uncertainty in $N$, the histogram and the heat. Even a nonbinomial histogram can test the interval model. Fitting $N$ to the heat would defeat the test.

**Ask whether history still matters.** Give two preparations different earlier loads. Match their present chemistry, length, temperature, resolved occupancy and every other input of the proposed state. Apply the same length step. Specify in advance the delay and the mean force to compare. If the statistic is a change from the initial force, match that force too.

Call the two responses $F_1$ and $F_2$. For absolute response tolerances $e_1,e_2$, residual input mismatch at most $\delta$ and justified sensitivity bound $L$, a common deterministic response rule requires

$$
|F_1-F_2|\leq e_1+e_2+L\delta.
$$ {#eq-muscle-match}

Insert the two predicted values between the observations and apply the triangle inequality. Repeated measurements require their own sampling analysis. A separation beyond the justified allowances establishes a missing distinction. I would then measure a candidate, such as the mechanical compliance of the preparation, independently and test its prediction after a new history.

When we first varied phosphate, we deliberately gave the muscle two different chemical conditions. In this second experiment I want the present conditions to agree. I want to know what the muscle can preserve of a difference that I have removed.

## Sources and further reading {.unnumbered}

J. E. Baker and colleagues, [*Biophysical Journal* **77**, 2657–2664 (1999)](https://doi.org/10.1016/S0006-3495(99)77100-6), Table 1 and Eqs. 3–4. The sample sizes for force and fraction, respectively, were four and six for scallop, six and five for rabbit. See also [Hill (1938)](https://doi.org/10.1098/rspb.1938.0050), [Baker and Thomas (2000)](https://doi.org/10.1023/A:1005615925390) and [Baker (2022)](https://doi.org/10.1021/acs.langmuir.2c01622).

[Addendum 165](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md), §§165.3–9, gives the binding and recurrence assignments. [Addendum 213](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-213-the-form-of-muscle.md), §§213.7–12 and 213.17, develops the finite area and the test. Its [Lean proof index](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/Addendum213/PROOFS.md) identifies the conditional heat calculation and balanced limit. [Addendum 234](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-234-physical-realization-is-constrained-by-mathematical-compatibility.md), §§234.2–3, gives the matched comparison.
