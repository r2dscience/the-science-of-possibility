# What Did Boltzmann Count?

In the middle of a paper Ludwig Boltzmann published in 1877 there is a table with fifteen rows. Two of them give the same answer in the last column.

| Row | Distribution of energy | Labeled arrangements |
|---:|:---:|---:|
| 9 | 0001114 | 140 |
| 11 | 0001222 | 140 |

Imagine that I have given you seven distinguishable molecules and seven equal units of energy. Give each molecule a number from one to seven. Under each number write down how much energy that molecule receives. A molecule can receive zero. Boltzmann called the resulting assignment a *complexion*.

Now sort the seven energies in increasing order. The assignment $4100101$ becomes $0001114$. You can still tell how many molecules have each energy. You can no longer tell me the energy of molecule number one.

To reconstruct row 9, choose the molecule that receives four units. There are seven choices. From the remaining six molecules choose three to receive one unit each. There are twenty choices. That leaves three molecules at zero. The product is 140.

In row 11 choose the molecule that receives one unit. Choose three of the remaining six to receive two units each. Again the product is 140. Every labeled assignment of the seven units belongs to exactly one of the fifteen rows. Together the rows account for 1,716 assignments.

Exchange the energies of the first two molecules in $4100101$. We have changed the assignment and preserved row 9. Now take two units from the molecule with four and give one to each of two molecules with one. We have changed the row and preserved its multiplicity.

If all I tell you is that the multiplicity is 140, what have I preserved of the difference between the two distributions?

<!--page-->

## One more unit of energy

Here I extend Boltzmann’s example. Keep the molecule labels. Add one unit to exactly one molecule and leave the other six energies alone. Our new total is eight. We can now count the ways to make this change, and we can count the different arrangements we can have when it is over.

Start with row 9. Each of its 140 arrangements offers seven choices of recipient. That gives 980 histories. In 420 of them the recipient started at zero, since each arrangement had three zeros.

Take the particular endpoint $0011114$, written here in molecule order. Which molecule received the additional unit? Any one of the four molecules now at one could have been at zero. Subtract the unit from any of those four and sort the energies. Each time you recover row 9. For instance, $0001114$ and $0010114$ both lead to the endpoint. The four predecessors differ in which labeled molecule was at zero.

This argument works for every arrangement on that branch. The 420 histories end in just $420/4=105$ different labeled arrangements.

Now begin with row 11. There are again three molecules at zero, so the number of histories on this branch is again 420. The final distribution is $0011222$. There are only two molecules at one from which we can take the unit back. The same 420 histories end in $420/2=210$ arrangements.

We now have a question that might distinguish the two distributions. *Can exactly two histories lead to the same endpoint?* Row 11 has already supplied 210 such endpoints. In row 9 we have yet to find one.

We can finish the comparison by repeating the calculation at each occupied energy level. It is short enough to do in full.

<!--page-->

## What a total can conceal

| Source | Change | Final row | Histories | Per endpoint | Endpoints |
|:---:|:---:|:---:|---:|---:|---:|
| 9 | $0\to1$ | 0011114 | 420 | 4 | 105 |
| 9 | $1\to2$ | 0001124 | 420 | 1 | 420 |
| 9 | $4\to5$ | 0001115 | 140 | 1 | 140 |
| 11 | $0\to1$ | 0011222 | 420 | 2 | 210 |
| 11 | $1\to2$ | 0002222 | 140 | 4 | 35 |
| 11 | $2\to3$ | 0001223 | 420 | 1 | 420 |

Read across the fifth line. The only molecule at one receives a unit. There are 140 ways for that to happen. At the end there are four molecules at two. Each can be the recipient, leaving 35 distinguishable endpoints. Within a source row the three branches have different final distributions, so we may add their endpoint counts.

Row 9 gives $105+420+140=665$. Row 11 gives $210+35+420=665$.

We have now counted the initial arrangements, the possible histories and the distinct final arrangements. The answers agree at every step. Even a perfect measurement of all three totals would leave the original comparison undecided. Yet the question *Can exactly two histories lead to the same endpoint?* separates the two rows without error. For row 9 the answer is no. For row 11 it is yes.

That is the advantage of asking what a specified change must preserve. When I move one energy unit back, I require the seven energies to recover a particular distribution. I can let the identity of the recipient vary as far as that requirement permits. The number of ways I can do this depends on the distribution I am required to recover.

Boltzmann printed that distribution in the middle column. It tells us what we must preserve in order to count another arrangement as a realization of the same state.

<!--page-->

## The One and the ones

Return to the four attachment sites. For $N$ distinguishable binary sites, with every assignment admitted, the multiplicity of the class with $m$ occupied sites is

$$
W(m)=\binom{N}{m}.
$$ {#eq-binomial}

For four sites the five counts are $1,4,6,4,1$. The two fours refer to different classes. One has one attachment to release. The other has three.

Let a boundary $B$ specify a finite domain of distinguishable realizations $\mathfrak M_B$ and the classes $\mathcal M_B$ in which they count together. We express the classification by a map

$$
\pi_B:\mathfrak M_B\longrightarrow\mathcal M_B.
$$ {#eq-classification}

The multiplicity of class $i$ is the number of realizations that give $i$,

$$
W_B(i)=|\pi_B^{-1}(i)|.
$$ {#eq-fiber}

In R²D I call the class, with the relationship that defines its membership, the *One*. Its members are the *ones* it counts. In Boltzmann’s table the numeral 140 gives the size of either class in our comparison. To say which One has that size we need the relationship in the middle column.

If every realization of one class can accompany every realization of another and distinct pairs remain distinct, their counts multiply. For positive counts the logarithms add,

$$
W_{AB}=W_AW_B,\qquad \ln W_{AB}=\ln W_A+\ln W_B.
$$ {#eq-product}

This gives a dimensionless additive measure $S=\ln W$. In the familiar modern microcanonical expression, Boltzmann’s constant supplies the physical entropy scale,

$$
S_{\mathrm{phys}}=k_B\ln W.
$$ {#eq-boltzmann}

Knowing $\ln 140$ still leaves us looking for the middle column.

The priority I assign to the middle column is the R²D reading of this example. The enclosing relationship determines which substitutions preserve one state. It also determines whether every pairing used in the product is possible. What becomes of the larger count if we change only that relationship?

<!--sources-->

## Sources and further reading {.unnumbered}

L. Boltzmann (1877), English translation by K. Sharp and F. Matschinsky, [*Entropy* **17**, 1971–2009 (2015)](https://doi.org/10.3390/e17041971), §I, p. 1978. The initial rows are Boltzmann’s. The comparison across energy totals follows [R²D Addendum 177](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-177-what-did-boltzmann-count.md), §§177.1–3. [Addendum 172](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-172-what-does-multiplication-preserve.md) discusses the conditions for multiplication across boundaries.
