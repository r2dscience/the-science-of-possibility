# Spin, Joint Occupation and Exclusion {#sec-spin-statistics}

I give you three spatial orbitals $A,B,C$. Initially there are two occupations of $A$, one of $B$ and none of $C$. Transfer one occupation from $A$ to $B$ and one from $B$ to $C$.

| First transfer | Start | Intermediate | End |
|:---|:---:|:---:|:---:|
| $A\to B$ | $(2,1,0)$ | $(1,2,0)$ | $(1,1,1)$ |
| $B\to C$ | $(2,1,0)$ | $(2,0,1)$ | $(1,1,1)$ |

If I show you just the last column, can you reverse the comparison? For electrons a doubly occupied spatial orbital can contain a spin singlet. In the first order the pair at $B$ is split last. In the second the pair at $A$ is split last. With spin-preserving transfers a later comparison can ask which two spin readings belong together.

## A turn and an exchange

A spin-half rotation about a unit axis $\mathbf n$ in the usual representation uses the Pauli matrices $\boldsymbol\sigma$,

$$
U(\mathbf n,\theta)=\cos(\theta/2)I-i\sin(\theta/2)\,\mathbf n\cdot\boldsymbol\sigma.
$$ {#eq-spin-rotation}

One full turn gives $-I$ and two give $I$. A common sign disappears from a squared magnitude. In an interference experiment a relative sign can matter. Rotating one contribution and interchanging two entries in an occupation record are different tests. To establish the exchange sign here I will start with the second test.

Even indefinite recurrence leaves repetition undecided. Simultaneously interchange $a,b$ in the catalogue $\{aa,bb\}$ and in $\{ab,ba\}$. Each interchange preserves its catalogue. The two positions have identical marginal counts. The first catalogue requires repetition, the second excludes it.

## What does a complete mode admit?

A spatial orbital leaves a spin distinction open. Now choose three *complete modes* in an orthogonal resolution. At occupation $m$ let $d_m$ be the dimension of the space of independent coherent expressions of one mode. Require $d_0=d_1=1$, use the same rule across modes and totals, and require separate composition before imposing a particular energy or total spin,

$$
\dim V_{abc}=d_a d_b d_c .
$$ {#eq-mode-composition}

Here $V_{abc}$ is the complex space for the indicated occupations. The three complete modes differ from the three spatial orbitals in the opening example. A spatial orbital that admits two independent spin readings has two one-occupation alternatives and fails $d_1=1$. Dimension belongs to this linear representation. Identifying it with a native multiplicity would require a further comparison.

Let $X,Y$ transfer one mark from $A$ to $B$ and $B$ to $C$, respectively. Let $x,y$ make the reverse changes. Products act from the right. Unavailable spaces give zero. Require the linear transfers on $V_{abc}$ to obey

$$
xX-Xx=(a-b)I,\qquad yY-Yy=(b-c)I,\qquad
xY=Yx,\qquad yX=Xy .
$$ {#eq-mode-returns}

These identities hold on formal words when we sum once over each eligible position. In the first difference all changes at distinct positions cancel by reversing their order. Returning at the same position leaves $a$ choices one way and $b$ the other. The requirement is that the comparison survive passage from words to the admitted expressions.

## How high can a last occupation be?

On $V_{m,0,0}$ with $m>0$, $xX=mI$ since $x$ is unavailable at the start. Thus $X$ is injective into $V_{m-1,1,0}$. It follows that $d_m\le d_{m-1}$. Every dimension is one until the first zero, after which all are zero.

Suppose the last allowed occupation is $p>1$. Start with a nonzero $v$ in $V_{p,1,0}$. Then $xv=0$ because $A$ is full and $yv=0$ because $C$ is empty. Compare $u=YXv$ and $w=XYv$. Both finish in $V_{p-1,1,1}$.

We have $xXv=(p-1)v$ and $yYv=v$. After $X$ the excess of $B$ over $C$ is two, so $yu=2Xv$. By commutation $yw=Xv$. Similarly $xu=(p-1)Yv$ and $xw=pYv$. Returning one more step gives these coefficients of $v$.

| Return | $u$ | $w$ |
|:---|---:|---:|
| $xy$ | $2(p-1)$ | $p-1$ |
| $yx$ | $p-1$ | $p$ |

The determinant is $2p(p-1)-(p-1)^2=p^2-1$. For $p>1$ the two columns are independent. So the two expressions must be independent. But separate composition at their destination gives $d_{p-1}d_1^2=1$.

The third mode has supplied a second route to a place that admits just one independent expression. Every finite positive capacity must therefore be one. Unlimited repetition remains possible. On a basis with one vector per allowed record, transfer coefficients $a$ for unlimited occupancy and $a(1-b)$ for binary occupancy both satisfy the four identities for a move from a source of count $a$ to a destination of count $b$. The return differences are $a(b+1)-b(a+1)$ and $a(1-b)-b(1-a)$ respectively. Both give $a-b$.

## What selects the electronic law?

Choose $A=1s\uparrow$ and $B=1s\downarrow$. Supply a nonzero same-spatial-orbital singlet $s$ in $V_{1,1,0}$. Spin raising gives $xs=0$. If $d_2>0$, the injection $X$ from $V_{2,0,0}$ onto the one-dimensional $V_{1,1,0}$ would give $s=Xv$ for some $v$. Then $0=xs=2v$, contradicting $s\ne0$.

This two-mode test selects binary occupation. The existence of a finite ceiling has done no work in that selection. Applying it to all electronic modes uses the common law. The conventional helium ground configuration $1s^2\,{}^1S_0$ supplies the assignment. A ground energy alone would leave the projected singlet unknown. If the spectroscopic analysis assumed exclusion in making the assignment, the argument checks consistency. Independent selection would require establishing that nonzero same-orbital singlet without using exclusion.

To obtain the sign, start with a word containing two copies of $a$. Its expression is zero. Require the summed transfer from $a$ to $b$ to preserve that zero. Changing any other position leaves both copies. The two remaining terms therefore sum to zero. For intervening word $Q$ and fixed ends $P,R$,

$$
[P\,b\,Q\,a\,R]=-[P\,a\,Q\,b\,R].
$$ {#eq-mode-exchange}

This is the Pauli exclusion principle for the specified complete modes together with its alternating linear representation. The sign appears in the expression. The count of available alternatives remains nonnegative.

## Atomic comparisons

One $p$ subshell has three angular alternatives and two spins at each. For the term assignments below we use orbital and spin coupling in which a term of angular orders $L,S$ has $(2L+1)(2S+1)$ magnetic substates. In carbon, one occupation each in $2p$ and $3p$ gives $6\times6=36$ magnetic substates. Assign both to $2p$ and we have $\binom62=15$. The symmetric angular combinations have dimensions one and five and pair with a spin singlet. The three alternating angular combinations pair with the triplet. The resulting terms are $\vphantom{P}^1S,{}^1D,{}^3P$.

For nitrogen $2p^3$ there are $\binom63=20$ selections. With three spins up the only orbital sum is zero. With two up and one down the counts at orbital projections $-2,-1,0,1,2$ are $1,2,3,2,1$. Removing the quartet $S$ contribution at zero leaves one doublet $D$ and one doublet $P$, giving $4+10+6=20$ including both spin directions. These are counts of projections. A count of spectral lines would require the transition rules as well.

A whole ideal shell admits $2n^2$ complete modes. The factor two here counts spin. The $2j^2$ of Chapter 38 counted possible changes within a single radial expression. Even a perfect match of the numbers would leave us asking what was preserved in going from one comparison to the next.

## Sources and further reading {.unnumbered}

[Addendum 214](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-214-what-must-occur-together.md), §§214.2–5, separates a repeated occurrence from joint repetition. [Addendum 238](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-238-three-modes-and-the-pauli-principle.md), Theorems 238.1–3 and §§238.8–10, develops the three-mode test, the two singlet pairings and the projection counts. Compare NIST’s level assignments for [helium](https://physics.nist.gov/PhysRefData/Handbook/Tables/heliumtable5.htm), [carbon](https://physics.nist.gov/PhysRefData/Handbook/Tables/carbontable5.htm) and [nitrogen](https://physics.nist.gov/PhysRefData/Handbook/Tables/nitrogentable5.htm).
