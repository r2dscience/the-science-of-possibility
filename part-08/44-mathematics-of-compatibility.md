# The Mathematics of Compatibility {#sec-mathematics-of-compatibility}

**Mathematical computation does not create native possibilities.** A computation is an EP realization of a description; its operations are not the native count domain. The owner’s identification and compatibility determine whether apparently independent factors may be multiplied. Correct marginal counts or an associative composition do not establish complete compatibility. These results challenge the projection of mathematical representations back into primitive reality.

## The distinction between a relation and its computation

Throughout this book we have taken the enclosing boundary to define the compatible realizations of its subordinate peers. We have then counted those realizations, projected them onto physical coordinates, and examined what remains readable under a change of boundary. These operations are mathematical. They also have an important consequence for computation: the process by which a scientist calculates a count is not the process by which the count domain is physically organized.

The eight coins in Part II illustrate the distinction. Their enclosing head count defines which joint binary arrangements are admitted. One can enumerate arrangements, calculate binomial coefficients, or use a generating function. Each method may produce the same answer, with very different computational costs. None of the methods determines which combinations the original enclosing specification admits. That specification precedes the calculation. R²D extends this logical ordering to the physical interpretation: an occurrence realizes an admitted possibility; it does not independently generate the complete possibility landscape.

We shall call a mathematical description of an enclosing relation an epistemic projection (EP) when emphasizing that it is a representation available to a reader. An EP can be precise or approximate, efficient or expensive, and sufficient or insufficient for a requested enclosing distinction. A computational operation on the representation is a realized operation of a computer or other calculating system. Its computational work must not be identified with the number of native possibilities of the represented system.

## Native identity and represented identity

Let $D$ be a finite domain of complete admitted comparison records specified by one enclosing owner. A native identification map $\rho:D\to\mathfrak M_B$ specifies what counts as one native realization, and a readable classification $\pi_B:\mathfrak M_B\to\mathcal S_B$ specifies its macrostate. Assume $\rho$ is onto the declared native domain. Then

$$
W_B(s)=\left|\{\rho(d):d\in D,\ \pi_B(\rho(d))=s\}\right|.
$$ {#eq-compat-native}

The braces in this expression matter. They form a set of native identities, not a multiset of presentations. If a computational representation repeats a particular native identity a hundred times, its native multiplicity has not increased. If an algorithm merges two native identities because it no longer needs to distinguish them, the original native multiplicity has not thereby decreased. A change in the operative boundary may replace identities, but deleting a model record is not by itself a physical replacement.

There is also a difference between computing a native cardinality and establishing complete admission. Two descriptions can have equal cardinalities and disagree about precisely which records are compatible. Chapter 9 illustrated this with two adjacent projections joined through an insufficient intermediate label. That example now becomes a general computational diagnostic.

## Exact composition

Consider three finite label sets $X,Y,Z$ and a complete relation $D\subseteq X\times Y\times Z$. Let $D_{XY}$ and $D_{YZ}$ be its projections. Their ordinary relational join is

$$
J=\{(x,y,z):(x,y)\in D_{XY},\ (y,z)\in D_{YZ}\}.
$$ {#eq-compat-join}

Necessarily $D\subseteq J$. For a fixed $y$, define $D_y=\{(x,z):(x,y,z)\in D\}$ and let $X_y,Z_y$ be its two projected images. The joined fiber is exactly $X_y\times Z_y$. Therefore

$$
J=D\quad\Longleftrightarrow\quad D_y=X_y\times Z_y\quad\text{for every admitted }y.
$$ {#eq-compat-rectangular}

This is a necessary and sufficient condition, not a heuristic. If a fiber lacks even one Cartesian combination, the adjacent descriptions introduce a spurious complete record. The appropriate correction is to retain the enclosing constraint or refine the interface. It is not to assign an independent physical existence to every branch of the joined representation.

For example, suppose a laboratory database records which preparations are compatible with an intermediate spectral classification and separately which outcomes are compatible with that classification. Even if both tables are correct, their join can generate preparation–outcome combinations never admitted by the complete experiment. The missing distinction could be a phase reference, a preparation setting, a chemical condition, or another response-relevant variable. Counting the output rows alone cannot diagnose the error.

[Figure 44.1 placeholder — show a complete two-triple relation, its two adjacent projections, and their four-triple join. Highlight the two spurious comparisons and the restored sufficient interface.]

## Sufficient interfaces and the cost of retaining context

The factorization theorem in Chapter 9 states that a response $F:D\to Y$ survives a read $q:D\to Z$ exactly when it is constant on every fiber of $q$. We can extend the same result to a family of tests. Suppose the enclosing owner permits contexts $t\in T$ and specifies responses $F_t(d)$. Define the profile

$$
\mathcal F(d)=(F_t(d))_{t\in T}.
$$ {#eq-compat-profile}

Two records are equivalent for this family if their profiles agree. The partition into profiles is the coarsest sufficient interface for the specified tests: any sufficient read must distinguish two records with different profiles, and the profile itself determines every response. This is a direct application of the factorization criterion.

Coarsest does not mean small. With $m$ independent binary tests, as many as $2^m$ profiles can be admitted. With other enclosing constraints there may be only a handful. Addendum 121 provides examples of both kinds of behavior in nested binary wells. Endpoint statuses can be sufficient for an adjacent-exclusion test when retained with the active count; additional parity probes can require exponentially many distinguishable profiles. A short expression for a relation need not supply a short exhaustive presentation of its response classes.

This observation is relevant to computational complexity but must not be mistaken for a complexity theorem. The existence of an exact interface does not guarantee an efficient algorithm to construct it. An explicit enumeration may cost more than a succinct symbolic calculation. Conversely, a small number of reported macrostates does not guarantee a tractable compatibility decision. To make a complexity claim one must specify an encoding, an input size, the requested output, and the computational resources used to obtain it.

## Independence belongs to the enclosing specification

A numerical factorization is not an independence certificate. Independent admission requires the complete Cartesian compatibility and native identification for the declared factors.

Multiplication of native multiplicities is justified when the declared joint domain has independent factors and the native identification respects their product. For finite domains $U,V$ and an admitted relation $\Gamma\subseteq U\times V$, the equation $|\Gamma|=|U||V|$ is equivalent to full Cartesian admission when the elements are precisely those ordered pairs. But equality of a pair of numerical totals in two otherwise unrelated representations cannot certify independence. The meaning of a factor is part of the owner's declared structure.

This point unifies several examples from earlier chapters. The paired quantum detector outcomes in Chapter 33 need not form an independently factorizable joint state. In Chapter 27 the same conserved interface counts admit different oriented closure geometries. In Chapter 43 two receiving classifications can preserve the same common distinction without that distinction being conserved through every exchange. In every case, a scalar count discards some organization. What it discards is determined by the read, and whether that loss matters is determined by the requested enclosing relation.

## What a computation establishes

A finite exhaustive calculation is a powerful consistency test when its domain is explicit. It can verify a native multiplicity, exhibit an admitted record, find a counterexample to a proposed identity, or test a composition rule. But an exhaustive calculation on an invented domain does not prove that nature realizes that domain. Nor does a computational representation produce additional physical possibilities simply by generating them.

The mathematical architecture developed in Addenda 120–122 gives a precise language for this difference. It allows us to investigate compatibility without supposing that a global native state is composed of unchanged subordinate identities. It also tells us when a computational reduction has discarded distinctions that an encompassing application requires.

The next chapter applies these results to a system that actually uses a representation to act: a finite controller. The controller's problem is not to enumerate an indefinitely branching universe. It is to retain the distinctions that matter for an enclosing goal.

**Canon reading:** Part I; Addenda 105, 108, 120–122 and 152. The exact join and profile results are finite relational statements; computational scaling depends on the declared representation and encoding.
