# What Must a Reading Preserve? {#sec-sufficient-record}

A laboratory keeps two notebooks. In the first, a preparation is entered alongside the spectrum observed just before a mechanical test. In the second, the spectrum is entered alongside the result. The entries are accurate. The notebooks have lost their common trial numbers.

For an example let there be two preparations, $a$ and $b$, a single resolved spectral class $x$ and two outcomes, $u$ and $v$. Before the numbers were lost, the complete record consisted of $(a,x,u)$ and $(b,x,v)$. These are invented records. We are going to grant the laboratory something an experiment rarely offers. Its list of permitted triples is exhaustive.

| Candidate | First notebook | Second notebook | Complete relation |
|:---|:---:|:---:|:---:|
| $(a,x,u)$ | Yes | Yes | Yes |
| $(a,x,v)$ | Yes | Yes | No |
| $(b,x,u)$ | Yes | Yes | No |
| $(b,x,v)$ | Yes | Yes | Yes |

A reader matching the two notebooks by spectrum gets four triples. The two extra triples introduce no new preparation, no new spectrum and no new outcome. Even a check that counts every distinct outcome separately will miss the error. What has disappeared is the correspondence.

## When two partial accounts suffice

Let $D\subseteq X\times Y\times Z$ be the complete admitted relation, and let $D_{XY}$ and $D_{YZ}$ be its two projections. Joining them by their common entry gives

$$
J=\{(x,y,z)\mid (x,y)\in D_{XY},\ (y,z)\in D_{YZ}\}.
$$ {#eq-compat-join}

Every admitted triple is recovered. To determine what else has entered, fix $y$ and write $D_y$ for the admitted pairs $(x,z)$ at that $y$. Write $X_y$ and $Z_y$ for the sets of their first and last entries. The join admits every combination in $X_y\times Z_y$. We have therefore proved the exact condition for reconstruction,

$$
J=D\quad\Longleftrightarrow\quad
D_y=X_y\times Z_y\quad\text{for every admitted }y.
$$ {#eq-compat-rectangular}

For the two notebooks we would have to allow either outcome with either preparation. Alternatively we could keep a common trial label. A more accurate measurement of $x$ would help only if the new reading preserved the required pairing.

## The sufficiency theorem

Often a scientist asks for much less than the complete triple. Perhaps either outcome is enough to show that a contraction occurred. The distinction lost by the notebooks would then make no difference to that answer.

Let $q:D\to X$ be a reading and $F:D\to Y$ the answer required of it. A rule $\bar F$ on the attainable readings gives the correct answer in every case, $F=\bar F\circ q$, **if and only if**

$$
q(d)=q(d')\quad\Longrightarrow\quad F(d)=F(d').
$$ {#eq-fiber-condition}

**Proof.** If the rule exists, equal arguments give equal results. Conversely, for a reading $x$ that actually occurs, choose any $d$ giving that reading and set $\bar F(x)=F(d)$. The condition guarantees that every choice gives the same value. This defines the rule on all of $q(D)$.

The force question of Chapter 1 has exactly this form once we specify the experimental conditions and what counts as agreement. It matters whether $q$ includes phosphate. It matters whether $F$ refers to steady force or to force at a specified delay after release. The theorem supplies neither the experimental resolution nor the conditions of the test.

## How small can the record be?

Suppose the same set $T$ of tests is available in every case. Write down the complete set of answers in a fixed order. This is the response profile

$$
\mathcal F(d)=(F_t(d))_{t\in T}.
$$ {#eq-compat-profile}

Two cases with different profiles must be distinguished by every record sufficient for all the tests. Conversely the profile itself suffices. In a finite domain the least possible number of labels is therefore the number of distinct profiles. The conclusion concerns the number of labels. Computing the label can still be difficult.

Take the six arrangements with two attachments. For a first test release the first site, if attached, and report how many attachments remain. For a second, begin again with the original arrangement and release the second site instead. Here are all the profiles.

| Original sites occupied | After releasing site 1 | After releasing site 2 |
|:---|---:|---:|
| $12$ | 1 | 1 |
| $13,\ 14$ | 1 | 2 |
| $23,\ 24$ | 2 | 1 |
| $34$ | 2 | 2 |

One test requires two labels. Both tests together require four. Add a separate release of site 3 and the fourth site can be inferred from the total. All six arrangements must now be distinguished. The muscle on paper has acquired no new sites. We have changed what a record of it must preserve.

In a physical experiment the same recorded interval may be compatible with several underlying values. We must then examine all cases that can give that record. If two histories admit an overlapping observation yet require different definite answers, no deterministic reading of that observation can always succeed. When some tests are unavailable in some cases, the minimum-label argument needs care. We can compare answers only where a test is shared.

The enclosing relationship can be specified exactly while a reading of its realizations leaves it undecided. We shall make use of this distinction at both limits of physical observation. First let us see what we can calculate with complete knowledge of a small enclosure.

## Sources and further reading {.unnumbered}

[Addendum 188](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-188-what-counting-cannot-identify.md) treats the limits of identification from a count. [Addendum 232](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-232-what-must-a-fixed-area-distinguish.md) applies the need for distinguishable continuations to a finite capacity. [Addendum 233](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-233-mathematics-before-occupancy.md), §233.2, gives the overlap test. [Addendum 234](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-234-physical-realization-is-constrained-by-mathematical-compatibility.md), §§234.1–5, gives the state and profile criteria, with a [formal proof guide](https://github.com/r2dscience/r2d-lean/blob/beedd632551a0f31c8a2ea2f885f21a2ef05dacc/Addenda233-235/PROOFS.md).
