# Motion Before the Moving Object {#sec-mechanical-motion}

I give you two momentum records from an experiment with two carts. Before their collision the first cart carried three units of momentum and the second carried minus two. Afterward the first carried minus one and the second carried two. Have we verified conservation of momentum?

The sums agree. I have neglected to tell you that I measured the first cart from the laboratory and the second from a carriage moving along the track. The number one, which we conserved so nicely, was the total momentum of the pair in neither of those frames.

## The marks on the track

Give the track a positive direction and two separated events that both observers can identify. For the Newtonian comparison let them share a time interval and use rulers with the same scale. If a cart advances by $\Delta\ell_a$ marks in the laboratory and a moving origin advances by $\Delta\ell_b$, the signed relative displacement in marks is

$$
d_{ab}=\Delta\ell_a-\Delta\ell_b=-d_{ba}.
$$ {#eq-mech-relative}

Take $L_\Phi$ meters per mark and $t_\Phi$ seconds per reference return. Over $\delta s$ returns the mean velocity read from the moving origin is

$$
v_{ab}=\frac{L_\Phi}{t_\Phi}\frac{d_{ab}}{\delta s}.
$$ {#eq-mech-calibration}

Suppose the laboratory marks are one meter apart and we compare uniform motion over one second. On the way in the first cart advances three marks while the carriage advances one. On the way out the cart recedes one while the carriage again advances one. In the carriage frame its velocities are $+2$ and $-2$ meters per second.

The first cart could contain a sealed volume of gas. Changing from one observer to the other leaves its temperature, volume and internal distribution in the rest frame of the container unchanged. A detailed inventory of that internal state would still leave us asking how many marks the observer passed during the measurement.

## One collision, two complete accounts

Use masses of one and two kilograms. With velocities in meters per second and momenta in kilogram meters per second, take the following ideal records. Each pair is ordered by cart.

| Reference | Incoming velocities | Outgoing velocities | Incoming momenta | Outgoing momenta |
|:---|:---:|:---:|:---:|:---:|
| Laboratory | $(3,0)$ | $(-1,2)$ | $(3,0)$ | $(-1,4)$ |
| Carriage | $(2,-1)$ | $(-2,1)$ | $(2,-2)$ | $(-2,2)$ |

The conversion used in the table is the Newtonian relation for a fixed mass,

$$
\mathbf p=m\mathbf v.
$$ {#eq-mech-momentum}

The laboratory gives a total momentum of three. The carriage gives zero. For a common shift of velocity $\mathbf u$, each cart’s momentum changes by $-m\mathbf u$. The total changes by the shift times the negative of the total mass. The laboratory and carriage accounts are therefore consistent.

The mixed sum in the opening question used the first entry in the first row and the second entry in the second row. It subtracted a constant two from the laboratory total, both before and after. It could have passed the same conservation test in a hundred trials. Its *changes* are useful here because both frames are inertial and the masses are fixed. To read it as the total in any particular frame we need the conversion to that frame.

This is a distinction I want to keep in mechanics. An equality can survive a loss of the relationship that tells us what the equal numbers measure.

## What can be added?

Consider a count of signed transfers over a specified interval. Give every crossing a direction and require agreement on the interface at which it was counted. Let $Q$ sum the signed contributions of a record. On disjoint parts of one such record,

$$
Q(h_1\sqcup h_2)=Q(h_1)+Q(h_2).
$$ {#eq-mech-additive}

That is an identity. Conservation needs a further condition. Each transfer internal to the pair must be registered on the two sides with opposite signs and the same magnitude, and the outer boundary must admit zero net external impulse. With this requirement a decrease of four on the first cart accompanies an increase of four on the second. Measuring just the first change leaves open whether the second cart or a stop attached to the laboratory received the impulse.

R²D assigns organizing priority to the complete comparison that distinguishes these cases. A contact measurement can tell us how the impulse was transmitted. The decision to count that impulse as internal to one system depends on which receivers belong to the comparison.

## What happened to the energy?

In a calibrated inertial frame the impulse of the net force on either cart is

$$
\Delta\mathbf p=\int_{t_1}^{t_2}\mathbf F\,dt.
$$ {#eq-mech-impulse}

With smooth motion and constant mass, taking the scalar product of the momentum rate with velocity gives

$$
\mathbf F\cdot\mathbf v=\frac{d}{dt}\left(\frac12 m|\mathbf v|^2\right).
$$ {#eq-mech-work}

In the laboratory the first cart loses four joules of translational kinetic energy and the second gains four. In the carriage the speed of each cart is the same before and after. Each kinetic energy change is zero. Both accounts give the same two impulses. The change of frame subtracts the scalar product of the frame velocity and each impulse from the corresponding work. For the pair the corrections cancel.

A force transducer could give me the entire impulse history without deciding which of these energy transfers I was reporting. To determine the work I would ask for the displacement relative to the specified receiver during the action of the force. This is the same question I asked when I assigned a displacement to one exchange in muscle.

Suppose we connect the carts by a spring and watch them repeatedly exchange momentum. What determines how often they return to the same separation?

## Sources and further reading {.unnumbered}

[Canon, Part IV](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-iv.md), Chapters 2–3, treats the reference and mechanical coupling. [Addendum 197](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-197-what-counts-as-one-event.md), §§197.1–4, identifies common comparisons. [Addendum 201](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-201-geometry-matter-and-motion.md), §§201.3–6, distinguishes occupancy and change. The cart records are constructed using Newtonian kinematics.
