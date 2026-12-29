# Fluid Mechanics {#sec-fluid-mechanics}

Divide a closed circuit of tubing into three sections. Measure the fluid in each section at the beginning and end of a minute. The three inventories are unchanged. How much went around the circuit?

The missing measurement is at a cross section of the tube. There is a second measurement I would make even if I were sure that no fluid had crossed. How much momentum was transmitted across that surface?

## Conservation before flow

Take the positive direction around the ring from 1 to 2, from 2 to 3 and from 3 back to 1. Let $j$ record the net amounts crossing the three interfaces in one interval. The inventory changes are $j_3-j_1$, $j_1-j_2$ and $j_2-j_3$. Each transfer leaves one region and enters another.

For any closed arrangement with this reciprocal accounting, put $-1$ at the departing region and $+1$ at the receiving region in each column of the incidence matrix $D$. With no internal sources or sinks of the inventory $n$,

$$
\Delta n=Dj,\qquad \mathbf 1^{\mathsf T}D=0.
$$ {#eq-fluid-inventory}

The total change is zero. To keep *each* inventory unchanged in our ring we need $j_1=j_2=j_3$. Both $(0,0,0)$ and $(7,7,7)$ work. A measurement at one interface recovers the missing circulation in this simple geometry.

Now keep the material at rest and put a partition across a straight section under pressure. A force on the partition can persist with no transfer of material. In a momentum account each side of an internal interface registers an opposite impulse. The walls, supports and pump must be included as receivers or entered as external terms. In R²D the common boundary determines which transfers are internal, which quantity each preserves and which net change at the outer boundary we have to explain.

## The assumptions behind a smooth field

Assign mass to the material register, area to the interface and duration to the comparison. Assume mass and flux can be represented by differentiable fields over the regions in question. Use the mass-weighted velocity $\mathbf u$ and the mass per volume $\rho$. The mass flux normal to a fixed surface of outward unit normal $\mathbf n$ is $\rho\mathbf u\cdot\mathbf n$. Integrating the negative outward flux and applying the divergence theorem to arbitrary fixed regions gives

$$
\partial_t\rho+\nabla\cdot(\rho\mathbf u)=0.
$$ {#eq-fluid-continuity}

Why does momentum require another term? Divide one region into contributions of mass $m_a$ with velocities $\mathbf v_a$. Write $\mathbf w_a=\mathbf v_a-\mathbf u$. The mass-weighted sum of the deviations vanishes. Expanding the second moment therefore gives

$$
\sum_a m_a\mathbf v_a\otimes\mathbf v_a
=\left(\sum_a m_a\right)\mathbf u\otimes\mathbf u
+\sum_a m_a\mathbf w_a\otimes\mathbf w_a.
$$ {#eq-fluid-flux}

Two equal masses passing in opposite directions have zero mean velocity and positive second moment along their direction of motion. The first term alone loses that comparison. In a continuum the first term per volume supplies the advective momentum flux. Momentum transmission relative to it can include both the effect of the deviations and interactions across a surface.

## What the surface transmits

Represent the force per area on a surface by the traction $\boldsymbol\sigma\mathbf n$. For a simple isotropic incompressible Newtonian fluid with pressure $p$ and dynamic viscosity $\mu$, use

$$
\boldsymbol\sigma=-p\mathbf I+2\mu\mathbf E,\qquad
\mathbf E=\tfrac12\bigl(\nabla\mathbf u+(\nabla\mathbf u)^{\mathsf T}\bigr).
$$ {#eq-fluid-stress}

The pressure supplies a normal constraint. The second term reads the rate of deformation. Contracting with $\mathbf E$ eliminates the pressure term because incompressibility gives $\operatorname{tr}\mathbf E=0$. The remaining conversion of mechanical power to heat per volume is $2\mu\mathbf E:\mathbf E\geq0$ for $\mu\geq0$. Pressure can still do work at the boundary.

These two measurements distinguish retained mechanical response from the background contribution associated with dissipation. To give the latter a value we have supplied a constitutive law and a viscosity. The recurrence counts alone give no value in pascal seconds.

Balance momentum on the same regions, over the same intervals, with body force per unit mass $\mathbf f$. Surface traction and body force account for the change remaining after advection,

$$
\partial_t(\rho\mathbf u)+\nabla\cdot(\rho\mathbf u\otimes\mathbf u)
=\nabla\cdot\boldsymbol\sigma+\rho\mathbf f.
$$ {#eq-fluid-momentum-balance}

On expanding the left side, the terms multiplying $\mathbf u$ cancel by continuity. For constant density and viscosity, the stress law then gives the incompressible Navier–Stokes equations,

$$
\rho\bigl(\partial_t\mathbf u+(\mathbf u\cdot\nabla)\mathbf u\bigr)
=-\nabla p+\mu\nabla^2\mathbf u+\rho\mathbf f,\qquad
\nabla\cdot\mathbf u=0.
$$ {#eq-fluid-navier-stokes}

## The tube as a measuring instrument

Return to the circuit. Insert a straight, horizontal, rigid cylindrical section of radius $R$ and length $L$. Between pressure taps at its two ends in a fully developed laminar stretch, measure a drop $\Delta p>0$. Assume steady axisymmetric axial flow, no slip and positive viscosity. Let $r$ be the distance from the axis and $u(r)$ the axial speed, with the prime denoting differentiation in $r$. With no axial body force the equation reduces to $\mu(ru')'/r=-\Delta p/L$. Regularity at the center and zero speed at the wall fix the two integration constants. The speed and volume per time are

$$
u(r)=\frac{\Delta p}{4\mu L}(R^2-r^2),\qquad
Q=2\pi\int_0^R r u(r)\,dr=\frac{\pi R^4\Delta p}{8\mu L}.
$$ {#eq-fluid-pipe}

The center speed is twice the cross-sectional mean. At the wall the fluid speed vanishes while the shear stress has magnitude $\mu|u'(R)|=\Delta p R/(2L)$. Multiplying by the wall area gives the pressure force $\pi R^2\Delta p$. The pressure work rate $\Delta p\,Q$ is dissipated in the section under these conditions.

We have four independent places to look. We can weigh the contents, collect the throughput, measure the force on the wall and compare the input power with the heating. A steady reading on the first instrument could coexist with positive readings on all the others.

Now keep the apparatus fixed and ask the instruments to resolve successively smaller regions. How far can we continue to give all four readings a common physical meaning?

## Sources and further reading {.unnumbered}

[Addendum 116](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-116-conservation-before-transport.md), §§116.15–18, separates inventory, advection and stress. [Addendum 118](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-118-navier-stokes-as-a-boundary-owned-physical-projection.md), §§118.3–14, gives the continuum assumptions and power accounting. The tube calculation uses the steady, fully developed Newtonian boundary conditions stated here.
