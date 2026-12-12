# Boltzmann's Unfinished Science

**Boltzmann’s definition has causal consequences.** The novelty is not the logarithm of a multiplicity. It is the priority of the enclosing classification that makes the multiplicity a number of microstates at all. A list of elementary configurations has no unique native macrostate, and a trajectory through that list cannot independently supply the classification it presupposes. R²D makes this logical priority an organizing premise of physical realization. This goes beyond standard use of coarse-graining, while sharing its mathematics.

## The definition that precedes the equation

One of the most productive relationships in science connects entropy with multiplicity:

$$
S_{\mathrm{phys}}=k_B\ln W.
$$ {#eq-boltzmann}

The physical entropy is expressed in terms of a dimensionless count $W$. To understand what the equation means, however, we must first specify what is counted. A microstate is a realization compatible with a given macroscopic description. The definition already contains a relationship between two levels of description.

R²D takes this relationship as its point of departure. The argument does not depend on denying the microscopic dynamics used in conventional statistical mechanics. It depends on distinguishing the existence of an admissible count domain from the occupation of an element of that domain.

## Four coins

The four coins are a presentation of an owner-defined domain, not primitive objects from which every later state identity is inherited. Changing the classification can alter native statehood without altering the presented elementary configurations.

Imagine a boundary that recognizes the head count of four distinguishable binary positions. A subordinate realization is represented by a string such as HHTT. The enclosing state is the head count, which can take five values. The multiplicities are

| Head count | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Compatible realizations | 1 | 4 | 6 | 4 | 1 |

For $N$ independent binary positions under this specified classification,

$$
W(m)=\binom{N}{m}.
$$ {#eq-binomial}

No coin needs to be tossed to calculate this landscape. Changing the occupied string from HHTT to HHHT changes the occupied macrostate from two to three heads. It does not change the number of strings assigned to either class.

The example is deliberately nonphysical at this stage. The binary positions are formal distinctions. Nothing is assumed about their energy, spatial separation, transition rates, or likelihood of being observed. The combinatorics also presupposes that all binary assignments are admissible within this example; a different enclosing compatibility need not admit them all.

> **Figure placeholder 2.1.** Display all sixteen strings grouped into five head-count classes, followed by a multiplicity plot. Highlight two successive occupied strings without changing the plot.

## A finite definition of statehood

For a boundary $B$, let $\Omega_B$ denote its admissible joint realizations and $\mathcal M_B$ its readable state classes. The classification is a map

$$
\pi_B:\Omega_B\longrightarrow\mathcal M_B.
$$ {#eq-classification}

The multiplicity of state $i$ is

$$
W_B(i)=|\pi_B^{-1}(i)|.
$$ {#eq-fiber}

The inverse image is the set of realizations classified as $i$. These formulas are elementary finite mathematics, but their interpretation is consequential. A realization does not determine the equivalence relation by which it is classified. The boundary supplies that relation.

For the same four binary positions, another boundary might classify parity, rather than head count. It would then recognize two states of eight realizations each. Neither table is an intrinsic property of an individually occupied string. Each expresses a distinct specified classification. In physical applications, the relevant boundary must be identified through the organization and measurements of the system, rather than selected arbitrarily to fit a desired result.

## Why logarithms appear

Logarithms reveal compatible multiplication but do not define independence. The scientific novelty is the owner’s prior product-admission relation, not the mathematical identity that follows.

If two admissible count domains are independently compatible, their joint multiplicity is the product of their multiplicities. If instead there are disjoint alternatives to realize a common state, their counts add. Thus, for independent factors,

$$
W_{AB}=W_AW_B,\qquad \ln W_{AB}=\ln W_A+\ln W_B.
$$ {#eq-product}

The additive entropy coordinate is therefore a convenient reading of a multiplicative count relation. For finite nonempty classes, this book uses the dimensionless entropy $S=\ln W$, distinguishing it from thermodynamic entropy $S_{\mathrm{phys}}$ with units. Physical mappings and ensemble-specific entropy expressions require their own conditions.

Independence is important. Two locally available alternatives need not be jointly compatible. For a fixed enclosing class, one generally has to count the allowed combinations, not blindly multiply marginal multiplicities. This restriction becomes central in the next chapter and in the recursive theory developed in Part II.

## What remains unfinished

Conventional statistical mechanics already uses boundary conditions, ensembles, conserved quantities, and constraints to define accessible states. R²D does not claim to discover those mathematical practices. Its proposed departure is to promote their count-defining role to the foundation of scientific statehood and causal organization.

A microscopic dynamical law can generate a sequence through a specified state space. But its ability to generate a sequence is not an explanation of why the state space has the specified classification. The two mathematical tasks are different. At fixed $\Omega_B$ and $\pi_B$, no sequence of realizations can change @eq-fiber. A physical process may change the enclosing relation, but then the count domain or classification has changed as well.

This is the first general result needed by R²D: occupancy and multiplicity can vary independently in the sense that occupancy may change while the entire multiplicity landscape remains fixed.

It does not establish a time evolution, a transition rate, or the second law. Those require further structure. It does establish that an account of change cannot replace the relation that makes that change countable.

## Further reading

- [R²D Canon, Part I, §§3.1–3.3 and Appendix A](https://r2dscience.github.io/r2d-canon-publication/canon/part-i.html).
- Gibbs, J. W. (1902). *Elementary Principles in Statistical Mechanics*. Yale University Press.
- Boltzmann, L. (1877). On the relationship between the second law of the mechanical theory of heat and probability theory (original German paper; English translation bibliographic details to be completed).
