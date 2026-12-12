# Orbital Mechanics {#sec-orbital-mechanics}

**The orbit closes before gravitational force is assigned.** Keplerian geometry and recurrence are directly accessible relationships. A force law can be inferred from them without making force the primitive organizer of the orbit. R²D places shared enclosing closure before the two protagonists that realize it. The Kepler deduction matters because the same observed inverse-square law admits this reversed explanatory ordering.

## Kepler before Newton

The observable starting point of planetary mechanics is a recurring relationship. Two gravitationally related bodies admit a relative configuration that returns. In the ideal isolated two-body problem, the geometry is an ellipse, its relative period is measurable, and its swept area increases uniformly with time. These three observations can be described before introducing a force as their primitive cause.

Kepler's laws supply the physical input: the bound relative orbit is elliptical; equal areas are swept in equal times; and for a family of orbits with the same calibrated gravitational parameter, $T^2/a^3$ is constant. The last qualification matters: in a two-body representation the parameter includes both masses. A planet of negligible mass compared with the central body approximates the familiar common solar value.

Let $a$ and $b$ be the semiaxes, $e$ the eccentricity, and $p=a(1-e^2)$ the semilatus rectum. With the origin at the focus, the observed polar shape and areal recurrence are represented by

$$
r(\theta)=\frac{p}{1+e\cos\theta},\qquad
\frac{d\mathcal A_{\mathrm{swept}}}{dt}=\frac12r^2\dot\theta=\frac{\pi ab}{T}.
$$ {#eq-orbit-kepler}

The area here is swept orbital area, not spherical enclosing area. Their distinct roles should remain visible throughout the reconstruction. The first classifies the recurring peer relationship; the second is an areal projection of a gravitational field boundary.

## The acceleration already contained in closure

The force representation is inferred from the measured complete orbital geometry and recurrence, rather than used to define what constitutes a closed orbit. This is the reversal of explanatory priority.

Write $j=r^2\dot\theta=2\pi ab/T$. Its constancy implies that the transverse acceleration $r\ddot\theta+2\dot r\dot\theta$ vanishes. The acceleration is radial. To determine its magnitude, let $u=1/r$. Then $\dot r=-j u'$ and $\ddot r=-j^2u^2u''$, where primes indicate differentiation with respect to $\theta$. The radial component is

$$
a_r=\ddot r-r\dot\theta^2=-j^2u^2(u''+u).
$$

For the ellipse, $u=(1+e\cos\theta)/p$, so $u''+u=1/p$. Consequently

$$
a_r=-\frac{j^2}{p r^2}=-\frac{\mu_G}{r^2},\qquad
\mu_G=\frac{j^2}{p}=\frac{4\pi^2a^3}{T^2}.
$$ {#eq-orbit-acceleration}

The last equality uses $b^2=a^2(1-e^2)$. Kepler's third law ensures that $\mu_G$ is common to the specified family of closures. This is an exact mathematical deduction from the selected empirical laws. No Newtonian force has been required to obtain the acceleration form. The physical mass calibration subsequently gives $\mu_G=G_N(M+m)$ for the isolated two-body system. The force representation then follows under the appropriate inertial mass read.

This is a concrete case of the scientific method proposed in R²D: begin with the complete observable relation and ask which successful projected law it already entails. The calculation does not claim that the Kepler laws themselves follow from the six primitive postulates.

[Figure 40.1 placeholder — elliptical relative orbit with focus, equal swept areas, and a diagram tracing the deduction from geometry and areal recurrence to radial acceleration.]

## Recurrence and scale

For a fixed gravitational parameter, the physical orbital frequency is

$$
f_{\mathrm{orb}}=\frac{1}{2\pi}\sqrt{\frac{\mu_G}{a^3}}.
$$ {#eq-orbit-frequency}

Larger bound closures recur more slowly. Doubling the semimajor axis increases the period by $2^{3/2}$, while increasing it fourfold increases the period eightfold. This is the physical scaling supplied by Kepler. R²D's recursive clock concerns a different quantity: the ordering of recurrence across native boundaries. The two are compatible in direction under the proposed gravitational read, but the orbital exponent $3/2$ cannot be obtained simply by relabeling a boundary index as a radius. Indeed, changing the orbit within one gravitational family is not necessarily recursive replacement.

A local orbit can be measured in considerable detail while the complete organizing relation of the encompassing gravitational system remains unavailable. This is why gravitational unreadability must be assigned to a specified recurrence and not to every measurable physical frequency.

## The atomic comparison

The two systems need not share a classical orbit. A common radial–angular compatibility can have distinct physical reads.

Chapter 36 introduced the joint radial–angular classification of the ideal hydrogen family. The common inverse-radius central physical problem admits both Keplerian ellipses and a quantized action representation. For a reduced mass $\mu$ and attractive central coupling $\kappa$, the classical bound energy is $-\kappa/(2a)$. The total bound action in the conventional central integrable representation is $\mathcal J=\sqrt{\mu\kappa a}$. If a selected quantum action calibration reads $\mathcal J=n\hbar$, then

$$
a_n=\frac{n^2\hbar^2}{\mu\kappa},\qquad
E_n=-\frac{\mu\kappa^2}{2n^2\hbar^2}.
$$

These equations give a precise consistency bridge. They use the inverse-radius coupling and the quantized action condition as physical inputs. In the quantum case, $a_n$ is a characteristic scale rather than a measured trajectory. In the classical case, no discretization of the allowed semimajor axes has been imposed. The two representations share a mathematical organization but do not share the same native state identity or physical calibration.

The research target of Addendum 148 is to specify an enclosing radial–angular compatibility that admits these complementary classes before either classical trajectory or quantum particle is installed as primitive. The result does not require that atoms be little planetary systems. The essential commonality is bound closure and the compatibility of its jointly readable relations.

## Beyond the ideal closure

Real gravitational systems contain additional peers, perturbations, relativistic corrections and dissipative processes. In the weak-field Schwarzschild approximation the leading periapsis advance per orbit of a test body is $6\pi G_NM/[a(1-e^2)c^2]$. Reproducing that relation requires the relativistic physical projection, not just the Newtonian closure deduction. Binary inspiral additionally requires the dynamical radiation and energy-balance reads.

Such refinements are not exceptions to the boundary-first program. They specify which enclosing comparisons must be included for the desired observational accuracy. The ideal closure provides a transparent first window; the general gravitational theory is a richer representation of complete compatibility. At the next horizon even the organizing recurrence associated with a retained boundary becomes inaccessible, and an areal thermodynamic read becomes central.

**Canon reading:** Canon Parts III–IV; Addenda 6–7, 35–39, 148. Conventional references: Kepler's laws, two-body central-force dynamics, Coulomb bound action and relativistic orbital precession.
