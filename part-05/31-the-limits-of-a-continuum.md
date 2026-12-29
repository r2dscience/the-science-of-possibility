# The Limits of a Continuum {#sec-continuum-limits}

Leave the pump, the tubing and the pressure taps of Chapter 30 in place. In the straight section select a small volume of fluid off the axis, away from the wall. Measure the mass in the volume, the fluid crossing one face and the shear transmitted across it. Now halve every dimension of the measuring region.

At nearly uniform density the mass becomes one eighth as large. At nearly uniform local speed and stress the volume rate through a face normal to the flow and the shear force across a face parallel to the flow each become one quarter as large. We can continue this calculation as far as we please. How far can we continue the measurements together?

## Which comparison fails first?

Suppose a particular method needs at least $N_{\min}$ units of material support to assign the local mass and velocity at a stated precision. Let $n_*$ be the effective density of that support and $V_*$ the volume. The requirement is

$$
N_*=n_*V_*\geq N_{\min}>0.
$$ {#eq-limit-support}

This is a condition on a physical representation. The number of independent contributions required by an averaging procedure, for example, depends on correlations and the allowed error. We must establish it for that procedure. It has a different meaning from the number of possible configurations $W$.

Imagine three instruments, each with its own necessary threshold. At our starting resolution let the ratios of available signal to required minimum be 64 for inventory, 64 for flow rate and eight for shear force. Keep the same observation interval and sensitivities. In this illustrative uniform patch the ratios change as follows.

| Halvings | Inventory | Flow rate | Shear force |
|---:|---:|---:|---:|
| 0 | 64 | 64 | 8 |
| 1 | 8 | 16 | 2 |
| 2 | 1 | 4 | $1/2$ |
| 3 | $1/8$ | 1 | $1/8$ |

At two halvings the shear measurement has dropped below its requirement. We could still infer a stress by assuming the viscosity law and a velocity gradient. We would have lost our independent local test of that law. A larger collecting surface or a longer observation might restore the measurement at the cost of changing the region or time interval it describes.

This example concerns particular instruments. A stronger obstruction follows if the physical comparison itself demands a positive minimum support and has a fixed finite upper density $n_{\max}$. Then even the largest available inventory in a sufficiently small volume falls below the minimum. An improved instrument can extend the comparison only if it changes one of those requirements or the physical representation.

## A shrinking core

Consider a different way in which the region can get smaller. In the forced incompressible Navier–Stokes construction described in the source below, the leading inner flow concentrates near an axis. Write $\tau=1-t$ for the dimensionless time remaining to the singularity. The characteristic radial and axial scales obey

$$
\ell_r\asymp\tau^{1/2},\qquad
\ell_z\asymp\tau^{1/2-h},\qquad 0<h<1/100.
$$ {#eq-limit-scales}

Here $\asymp$ means bounded above and below by fixed positive multiples as $\tau$ tends to zero. The radius shrinks faster than the height. The volume of a region following these scales is of order

$$
V_{\mathrm{core}}\asymp\ell_r^2\ell_z\asymp\tau^{3/2-h}.
$$ {#eq-limit-volume}

The leading axial and swirling speeds have characteristic magnitude $U_{\mathrm{core}}\asymp\tau^{-1/2-h}$. Take a fixed positive mass density and fixed dimensional reference units. Write $M_{\mathrm{core}}$ for the mass at the core volume scale. The following products give the characteristic mass, momentum and twice the kinetic energy, respectively.

$$
\begin{aligned}
M_{\mathrm{core}}&\asymp\tau^{3/2-h},\\
M_{\mathrm{core}}U_{\mathrm{core}}&\asymp\tau^{1-2h},\\
M_{\mathrm{core}}U_{\mathrm{core}}^2&\asymp\tau^{1/2-3h}.
\end{aligned}
$$ {#eq-limit-extensives}

All three exponents are positive. The characteristic speed grows while all three extensive scales vanish. A net vector momentum could be smaller still because opposite directions cancel.

## What passes through the core?

An axial face has area of order $\tau$. Suppose the axial speed on the sampled part of that face is comparable to the characteristic speed and that part occupies a fixed fraction of the area. The magnitude scale of the mass passing per unit time then varies as $\tau^{1/2-h}$. The corresponding advective momentum rate has an additional speed factor and varies as $\tau^{-2h}$. It can grow even while the momentum stored in the core decreases.

Integrate that last scale over the final interval of width $\epsilon$. The result is $\epsilon^{1-2h}/(1-2h)$, which tends to zero. A growing instantaneous rate can therefore accompany a declining accumulated transfer. These are conditional magnitude estimates. Computing an actual signed flux needs the full profile on an oriented surface.

A change of order $U_{\mathrm{core}}$ across a radius would also require a rate of deformation of order $\tau^{-1-h}$ if it enters the symmetric velocity gradient without cancellation. The shear calibration has to remain valid over that range as well.

## A bound on joint readability

Let $V_{\mathrm{core}}\leq A V_0\tau^{3/2-h}$ in the scaling range, where $V_0$ supplies the volume unit and $A$ is a fixed positive bound. Even at the largest support density, the material requirement must fail whenever

$$
\tau<\left(\frac{N_{\min}}{A n_{\max} V_0}\right)^{1/(3/2-h)}.
$$ {#eq-limit-threshold}

This gives an interval of guaranteed failure under the stated conditions. The stress law, the forcing apparatus or the shared clock calibration could cease to apply earlier. The mathematical construction specifies a smooth forcing. Assigning a physical source to it is a further task.

We have asked when one physical preparation can support the inventory, throughput and constraint measurements used in a continuum equation. The bound leaves the mathematical regularity question for that equation unchanged. It also leaves open which larger-scale measurements remain reliable. The total impulse on the wall of the tube might still be accessible when the stress on our smallest patch is lost.

In R²D the next question is which differences can be replaced together while preserving the response that we still require. At the quantum horizon we meet a related problem in a different form. We can recover a count. Can we recover the identity of what we counted?

## Sources and further reading {.unnumbered}

OpenAI, [*Finite time blowup for Navier–Stokes*](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf), §2.1, pp. 3–4, supplies the leading core scales. [Addendum 119](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-119-navier-stokes-singularity-joint-mechanical-readability.md), §§119.2–11, gives the physical support argument and conditional flux and stress estimates. [Addendum 185](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.md), §§185.6–9, develops the distinction between a surviving reading and recovery of the omitted comparison.
