# Hamiltonian Mechanics {#sec-hamiltonian-mechanics}

A spring returns to its initial extension twice during a cycle if we choose an extension strictly between the turning points. Plot momentum against extension and the two passages separate. On one the momentum is positive, on the other negative. To recover one circuit from the separate records we have to know which momentum belongs with which extension.

For two springs we have four readings. A transformation could preserve the volume occupied by the four readings together while doubling the area of the first pair and halving the area of the second. Hamiltonian motion preserves a more specific relationship. How much of that relationship can we construct from the way returns fit together?

## Two junctions and three channels

Join two junctions by three channels. Give all three the same positive direction, from the second junction to the first. For a vector $z$ of signed channel transfers, the changes of inventory at the junctions are $Dz$ with

$$
D=\begin{pmatrix}1&1&1\\-1&-1&-1\end{pmatrix}.
$$ {#eq-ham-junction}

A return of both inventories requires $z_1+z_2+z_3=0$. Two independent circuits suffice to describe every such integer transfer. Take $(1,-1,0)$ and $(0,1,-1)$. The first goes out on one channel and back on another. The second uses the other pair.

Now imagine the channels as narrow ribbons attached to two disks. Put a mark on the edge of one ribbon and trace the edge until you come back. How many separate boundaries will you have to trace to mark the entire edge of the assembly?

## Which side continues?

Label the channel ends $1^+,2^+,3^+$ at the first junction and $1^-,2^-,3^-$ at the second. Give the ribbons no twist. One tracing step crosses a channel to its opposite end, then takes the next end in the cyclic order at the destination disk. The first disk has order $(1,2,3)$. Try two orders at the second.

| Second disk | Successive ends in each closed trace |
|:---|:---|
| $(1,2,3)$ | $(1^+,2^-,3^+,1^-,2^+,3^-)$ |
| $(1,3,2)$ | $(1^+,3^-)$ and $(1^-,2^+)$ and $(2^-,3^+)$ |

Check the first step from $1^+$. In the first assembly the successor of $1^-$ is $2^-$. In the second it is $3^-$. The matrix of inventory changes is identical in both.

Close each boundary with a disk. For a connected closed orientable surface of genus $g$, with $V$ vertices, $E$ edges and $F$ faces, the Euler relation is

$$
2-2g=V-E+F.
$$ {#eq-ham-euler}

Here $V=2$ and $E=3$. One face gives a torus. Three faces give a sphere. On the sphere each circuit can be contracted to a point. On the torus we can retain two independent circuits with a signed crossing. A tally of the three channel transfers would have left us unable to tell which surface we had made.

The extra experimental information concerns which side continues through the junction. A list of the times at which the channels were used would answer a different question. This distinction is the reason for specifying the attachment before calculating the geometry.

## Counting oriented intersections

Give a surface an orientation. At a transverse intersection count $+1$ if the two directed tangents in their given order agree with it and $-1$ otherwise. Reversing the order reverses the sign. Deforming a circuit can introduce a pair of opposite crossings without changing the sum.

For two pairs of generators take an octagon whose sides, in order around its boundary, are

$$
a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}.
$$ {#eq-ham-attachment}

Identify like labels respecting their arrows. This gives the standard oriented two-handle surface. Choose the two circuits on each handle to cross once positively and those on separate handles to miss one another. Let $x$ and $y$ be integer column vectors specifying how many times each circuit is traversed, with signs for direction. Counting intersections by addition in the ordered basis $a_1,b_1,a_2,b_2$ gives

$$
I(x,y)=x^{\mathsf T}\mathbb J_2y,\qquad
\mathbb J_2=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}.
$$ {#eq-ham-intersection}

The matrix squares to minus the identity. Its inverse therefore exists even after reduction modulo any integer greater than one. Every nonzero class has a partner that detects it. A linear change $M$ preserves all these comparisons precisely when

$$
M^{\mathsf T}\mathbb J_2 M=\mathbb J_2.
$$ {#eq-ham-symplectic}

This is the symplectic condition. The attachment has given us an example of an enclosing relationship rich enough to specify it. Conservation of an inventory alone left the attachment open.

## From cells to a continuous measure

For $g$ pairs, reducing the integer coordinates modulo $N$ gives $N^{2g}$ labels. At resolution $2N$ each old label has $2^{2g}$ preimages under modular reduction. Uniform weights agree across these reductions. They give us a consistent system of finite comparisons.

To obtain a real phase space we now choose a real extension of the lattice and identify points differing by lattice translations. In the resulting torus subdivide every side of the unit cell in half at each step. Each half-open cell at depth $r$ has weight $2^{-2gr}$ under equal subdivision. These weights agree with ordinary volume on every dyadic cell. Since the cells generate the Borel sets, the normalized measures agree on the torus.

The alternating pairing extends in these coordinates to the two-form

$$
\omega=\sum_{j=1}^{g}dx_j\wedge dy_j.
$$ {#eq-ham-form}

Its top product $\omega^g/g!$ gives the same volume in the chosen orientation. Preserving $\omega$ preserves that volume. On the real four-dimensional space the scaling $(x_1,y_1,x_2,y_2)\mapsto(2x_1,y_1,x_2/2,y_2)$ illustrates why the converse fails. Its determinant is one, but the two terms of $\omega$ acquire different factors.

## What sets the motion?

To read the pairs as positions and momenta we need the scale of action. To evolve them we need a clock and a generator. For canonical coordinates $(q_j,p_j)$ take $\omega=\sum_j dq_j\wedge dp_j$ and specify a smooth Hamiltonian $H$. Requiring the pairing of the velocity field $X_H$ with each test displacement to equal the change of $H$ along it, $\iota_{X_H}\omega=dH$, gives

$$
\dot q_j=\frac{\partial H}{\partial p_j},\qquad
\dot p_j=-\frac{\partial H}{\partial q_j}.
$$ {#eq-ham-equations}

Since $d\omega=0$, the change of the form along this flow is $d(dH)+\iota_{X_H}d\omega=0$. For the carts, $H=p^2/(2m)+k_s q^2/2$ recovers the conservative relative motion of Chapter 28. Many other generators would preserve the same pairing.

The enclosing comparison has determined what the changes must preserve. A fluid gives us the complementary problem. How much of its motion can we describe when individual paths have been discarded but the transfers across each boundary remain measurable?

## Sources and further reading {.unnumbered}

[Addendum 154](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-154-operational-junction-records-and-two-dimensional-closure.md), §§154.8–11, gives the two circuit traces. [Addendum 153](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-153-symplectic-pairing-from-enclosing-closure.md), §§153.3–8, treats the signed intersection pairing. [Addendum 155](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-155-classical-liouville-measure-from-compatible-finite-counts.md), §§155.6–10, gives the real completion, equal-cell measure and conditional invariance. [Addendum 204](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-204-when-can-the-ones-be-replaced-separately.md), §§204.3–6, addresses the requirements for separate readings to recombine.
