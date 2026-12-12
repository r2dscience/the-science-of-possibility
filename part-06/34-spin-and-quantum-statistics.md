# Spin and Quantum Statistics {#sec-spin-statistics}

**Spin is not a tiny object rotating.** The spinor sign and angular response are complete recurrence and comparison relations. R²D begins with native orientation classes and incidence, not a rotating particle that must somehow generate these algebraic features. The distinction between a return of a projected orientation and a return of the complete recurrence representation is the central organizing issue.

## Rotation as a complete recurrence comparison

Spin is not the rotation of a tiny classical sphere. Its experimentally measured properties involve angular-momentum projections, correlations between differently oriented detectors, and the phase response to rotation. R²D asks what complete oriented recurrence can survive when the corresponding subordinate classical motion is not jointly readable.

The distinction between return of a projected geometry and return of a complete recurrence record is familiar from earlier chapters. Two records may have identical endpoints and different enclosing comparisons. Here that distinction becomes especially important: a rotation by $2\pi$ can return the ordinary spatial orientation while changing the sign of a spinor amplitude relative to an unchanged reference. A rotation by $4\pi$ restores the spinor itself.

A finite illustration is the cyclic domain $\mathbb Z_4$ with complex character $z_j=i^j$. Reading only $j\bmod2$ identifies records $j$ and $j+2$; the complete character distinguishes them by a sign. This supplies a simple exact example of a two-to-one read and a retained phase distinction. It does not by itself derive the topology of three-dimensional rotations or the physical spin group.

In the conventional spin-half representation, a rotation through angle $\theta$ around unit axis $\mathbf n$ acts as

$$
U(\mathbf n,\theta)=\cos(\theta/2)I-i\sin(\theta/2)\mathbf n\cdot\boldsymbol\sigma,
$$ {#eq-spin-rotation}

where $\boldsymbol\sigma$ denotes the Pauli matrices. Thus $U(2\pi)=-I$ and $U(4\pi)=I$. The minus sign has no effect on an isolated global-phase-invariant probability, but can be read relative to a coherently compared reference. The R²D interpretation assigns the sign to complete recurrence compatibility, rather than to a hidden geometrical revolution of an independently defined particle. Selection of the physical $SU(2)$ representation and its relation to $SO(3)$ requires the rotational comparison structure.

[Figure 34.1 placeholder — show two complete turns of a spinor phase against one ordinary orientation cycle, with a reference arm demonstrating the significance of relative sign.]

## Finite angular classifications

The ladder coefficients follow from the specified symmetric incidence valuation. Their significance is that angular-response algebra can be constructed before assigning a microscopic spinning protagonist.

A useful consistency model arises from $N$ equivalent binary possibilities. The symmetric class with $k$ positive labels has multiplicity $\binom Nk$. Define a normalized formal basis $|k\rangle$ for its equal-weight symmetric representation. Adding one positive label, summed over all positions, gives the coefficient $\sqrt{(N-k)(k+1)}$ between $|k\rangle$ and $|k+1\rangle$. To see this, count the $\binom Nk(N-k)$ incidences from the original class to its neighbors and divide by $\sqrt{\binom Nk\binom N{k+1}}$. The reverse coefficient follows by transposition.

With $j=N/2$ and $m=k-j$, these coefficients are precisely the dimensionless angular-momentum ladder weights

$$
J_+|j,m\rangle=\sqrt{(j-m)(j+m+1)}|j,m+1\rangle.
$$

The reverse operator is $J_-=J_+^\dagger$, and $J_z|j,m\rangle=m|j,m\rangle$. Applying both orders of the ladder operators to $|j,m\rangle$ gives $[J_+,J_-]|j,m\rangle=2m|j,m\rangle$. The other commutators follow from the unit change of $m$. This is exact algebra for the declared symmetric classification; physical angular momentum additionally requires the factor $\hbar$ and the appropriate rotation/readout mapping. It provides a count realization of the algebra without assuming a classical rotor. Addendum 106 develops this construction for finite nuclear angular manifolds and quadrupole spectroscopy.

## Exclusive and repeatable occupancy revisited

Chapter 19 established the occupancy mathematics without particle ontology. Let a selected single-mode boundary admit either $m=0,1$ or $m=0,1,2,\ldots$, with successive support ratio $q$. The exclusive and repeatable mean occupancies are respectively

$$
\bar m_{\mathrm{ex}}=\frac{q}{1+q},\qquad
\bar m_{\mathrm{rep}}=\frac{q}{1-q},\quad 0<q<1\text{ for the latter}.
$$

Under the grand-canonical calibration $q=\exp[-(\epsilon-\mu)/(k_BT)]$, these reproduce the Fermi–Dirac and Bose–Einstein forms. The repeatable class with $m=2$ is a native occupancy classification: it does not assert that two independently identifiable objects occupy one state. The exclusive class does not require a quantum mechanism to explain every occurrence of binary occupancy; myosin switches already provide a thermal example of the same algebra.

In physical quantum mechanics, antisymmetric exchange amplitudes vanish for identical occupied single-particle modes, since $\psi(x,x)=-\psi(x,x)$ implies zero. Symmetric exchange permits repeatable occupancy. These are representation statements about the joint quantum state. The spin-statistics theorem relates spin and exchange symmetry under the assumptions of relativistic quantum field theory. Neither the binary combinatorics nor the spinor sign example alone derives that theorem. The R²D task is to specify complete oriented exchange compatibility capable of admitting the corresponding sign and occupancy classes, then to establish its physical read.

The important ordering is that the complete boundary decides which joint classifications exist. Statistics normalize their weights, and spin is an orientation-sensitive read of recurrence. The two can be related by a particular complete quantum architecture without making an independently persisting particle the prior organizing entity.

[Figure 34.2 placeholder — compare exclusive and repeatable occupancy classes as in Chapter 19; add symmetric/antisymmetric exchange phase reads as a distinct layer.]

**Canon reading:** Canon Parts III–IV; Addenda 72–73, 106, 128–130; Chapter 19 of this book.
