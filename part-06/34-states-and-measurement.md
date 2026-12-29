# States and Measurement {#sec-quantum-measurement}

A light source is gated. Every time the gate opens I record its setting, the setting of an analyzer and which of two detectors responds. I have three binary entries per accepted trial. A colleague asks me for all the comparisons between pairs of entries. If I give her every one of those tables, can she tell me what either detector did at a particular pair of settings?

## The experimental unit

Consider two constructed records. In each row every triple occurs once. Its entries give the source setting, the analyzer setting and the detector label, in that order.

| Record | Settings $00$ | Settings $01$ | Settings $10$ | Settings $11$ |
|:---|:---:|:---:|:---:|:---:|
| Even parity | $000$ | $011$ | $101$ | $110$ |
| Odd parity | $001$ | $010$ | $100$ | $111$ |

Choose any two digit positions and read them across all four triples. Every pair of binary values occurs once in each record. Yet at every pair of settings the two records predict opposite detector labels if we repeat the indicated rule.

My colleague needs to know which three readings belonged to a single opening of the gate. In an actual experiment that unit might depend on the trigger, propagation delays, coincidence window and recovery of the detector. If a trial can end in silence or in two responses, we must include those outcomes or specify the selection that removed them. A bias in this selection can survive excellent agreement of the separate count rates.

R²D begins with the joint preparations admitted by the source, analyzer, detector and reference. An occupied detector state realizes a distinction within that relationship. An amplifier can make the distinction available farther away. A memory can preserve it longer. The time at which I examine the record need play no part in any of those operations.

## A thermodynamic receiver

Fix the preparation and settings $q$. In a comparison restricted to the two single responses, let $c_0,c_1$ be positive occupancies. Take differences from response 0 to response 1. Postulate 2 gives

$$
\ln\frac{c_1}{c_0}=\Delta\tau_D+\Delta A_{D\mid q}.
$$ {#eq-detector-occupancy}

Here $\Delta\tau_D$ is the log ratio of occurrence counts. The subscript $D$ refers to the detector and $D\mid q$ to the detector in the specified preparation. The second term compares enclosing possibility after retention. If the two occurrence counts are equal, set $a=\Delta A_{D\mid q}$. Solving for the fraction in response 1 gives

$$
\frac{c_1}{c_0+c_1}=\frac{1}{1+e^{-a}}.
$$ {#eq-detector-binary}

At $a=\ln 3$ the fraction is three quarters. Change the occurrence ratio to two at the same $a$ and the fraction becomes six sevenths. To use either value as a probability for a fresh trial requires a reproducible sampling comparison. To predict it from a physical preparation requires an independent determination of the terms on the right. Inferring $a$ from the detector fraction would give me a convenient way to describe a result I already have.

## A family of measurements

Take two equal detector fractions. In a complex two-dimensional representation the vectors $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$ give those same fractions in the coordinate basis. Now use the two vectors themselves as the analyzer basis. Under the squared-projection rule the first preparation goes entirely to the first output and the second to the other. The measurement that separated them was a comparison of relative phase.

A cyclic reference with $N$ positions permits the representation $z_k=\exp(2\pi i k/N)$. Advancing by two specified amounts multiplies their phase factors. Two distinct characters are orthogonal because the sum of successive powers of a nontrivial $N$th root of unity vanishes. A physical theory has to tell us which comparisons preserve such phases and which change of analyzer implements the indicated transformation.

What is needed to obtain the Born measure across different settings? The following argument has four inputs.

1. Represent the alternatives in a finite complex Hilbert space of dimension at least three.
2. Represent a complete sharp measurement by mutually orthogonal projectors summing to the identity. Admit the full family of these decompositions.
3. Assign nonnegative weights that add on orthogonal alternatives and give unit weight to the identity.
4. Assign a projector the same weight wherever it occurs in these decompositions for this preparation.

Gleason’s theorem then gives a positive operator $\rho$ of unit trace with $p(P)=\operatorname{Tr}(\rho P)$. For a pure state and a one-dimensional output this gives $|\langle j|\psi\rangle|^2$. In dimension two the projector assumptions alone leave additional assignments possible. The two-output example used the rule to make its prediction.

Counting exclusive outcomes at one boundary gives additivity there. Identifying the same projector across settings asks for a further physical correspondence. That is where I would look for evidence bearing on the representation.

## What the first detection leaves available

For an ideal sharp measurement with the Lüders state change and a positive probability for $j$, the state used for the next comparison is

$$
\rho_j=\frac{P_j\rho P_j}{\operatorname{Tr}(\rho P_j)}.
$$ {#eq-quantum-update}

Repeating that projection immediately with no intervening change gives $j$ with certainty, since $P_j^2=P_j$. A detector that absorbs its input can have the very same probabilities for the first record and leave nothing to which we could apply that second test. A specification of how the receiver continues is essential.

I can therefore ask a detector to settle two different questions. Which response was realized? Which distinctions between the alternatives remain available for a subsequent comparison? Interference provides a particularly sensitive answer to the second.

## Sources and further reading {.unnumbered}

[Addendum 207](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-207-occupancy-before-observation.md), §§207.1–3, gives the parity construction. [Addendum 233](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-233-mathematics-before-occupancy.md), §§233.1–3, gives the ordering of admission and occupation. [Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), Postulate 2, supplies the occupancy relation. See A. M. Gleason, [“Measures on the Closed Subspaces of a Hilbert Space”](https://mathweb.ucsd.edu/~nwallach/gleasonq.pdf), *Journal of Mathematics and Mechanics* **6**, 885–893 (1957), for the measure theorem.
