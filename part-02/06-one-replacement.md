# What Counts as One Replacement? {#sec-recursive-replacement}

On a bicycle I can mark the height of the crank axle on the frame and count how often my right pedal passes that mark. A second observer can stand beside me and count turns of the crank. Once we are underway our answers can differ by a factor of two.

The pedal passes the mark once going down and once coming up. Add a direction to the crossing and measure from one downward crossing to the next, pedaling continuously forward. The two observers can now count the same turns. To learn how far I have traveled we will need a comparison neither of us has yet made.

## The passage and its consequence

Consider the turn from one selected crossing to its next return. I can change my cadence during that turn. A turn can take more time uphill than downhill. The crank can regain its orientation while the bicycle advances. The word *return* specifies a relationship that is restored. It leaves open what else has changed.

The distinction becomes exact in a small system. Begin with five light marks $A,B,C,D,E$. A letter in a record means reverse the color of that mark. Compare two passages.

| Passage | After one reversal | After two | After three |
|:---|:---|:---|:---|
| $ACA$ | $A$ dark | $A,C$ dark | $C$ dark |
| $ECE$ | $E$ dark | $E,C$ dark | $C$ dark |

In one case $A$ returns. In the other $E$ returns. In neither does the whole pattern return. Under a comparison that reads the net change, both passages realize *one reversal of C*. Even a complete film of $A$ by itself could show a return when nothing had happened to $C$.

One can now use that single reversal as a member of a longer passage. For example, require a reversal of each of the five marks. When all five are dark, every pair that agreed at the beginning agrees again. A boundary that distinguishes light from dark sees five changes. A boundary that reads every pairwise agreement sees a return. The two boundaries are quite specific about what they preserve.

A *local return* is a path ending in its initial readable class. It counts as a *closure* relative to the next boundary when it is compatible with at least one enclosing occurrence. In an *asymmetric closure* the opposed legs are realized under different enclosing compatibilities or constraints.

## The direction of explanation

Let $\chi_{n+1}^{(r)}$ denote a specified enclosing occurrence. Let $\mathcal C_{n,a}$ be the closures of the peers participating in an admitted realization, with $a$ ranging over the peer set $I_n$. R²D distinguishes the two relations

$$
\chi_{n+1}^{(r)}\Longrightarrow
  (\mathcal C_{n,a})_{a\in I_n},
\qquad
(\mathcal C_{n,a})_{a\in I_n}
 \overset{\kappa_n}{\longmapsto}\chi_{n+1}^{(r)}.
$$ {#eq-causal-carry}

The first specifies the compatibility required of the participating closures. Many families may qualify. The second reads one completed realization under that enclosing specification. The context of the comparison is understood in $\kappa_n$. A return of the pedal alone cannot specify an advance along the road.

I call this replacement of the subordinate ones by the One in an enclosing count *recursive replacement*. The pedal remains available for the next turn. A molecule remains available for the next binding comparison. The identity carried into the next count can be the completed passage, even when the identity of the particular participant is lost.

## When multiplication carries a count

The chainring has 48 teeth. The driven sprocket has 16. With the chain engaged and no slip, one full forward turn of the crank advances the chain by 48 teeth and turns the sprocket three times. I make two turns before a bend in the road and three after. The driven counts are six and nine.

A second ride gives the same five turns of the crank and fifteen of the driven sprocket. This time I use a conversion of two on the first two turns, then three, four and four on the last three. I have four turns before the bend and eleven after.

| Ride | Driven turns before the bend | After | Whole ride |
|:---|---:|---:|---:|
| Fixed gear | 6 | 9 | 15 |
| Changing gear | 4 | 11 | 15 |

Adding the disjoint tallies works on either ride. What permits us to multiply *each* partial count by three on the first ride is the conversion that holds for every complete turn. Division of the grand totals gives a mean that both rides share.

There is a related issue when we count possibilities. Suppose there are $m$ possible ways of realizing the first passage and $n$ ways of realizing the second. If every first passage can be followed by every second one, and the pairs remain distinct, we have $mn$ ways. If completing the first leaves only $r(u)$ continuations after alternative $u$, we have

$$
\left|\{(u,v)\mid v\text{ can follow }u\}\right|=\sum_{u}r(u).
$$ {#eq-successor-sum}

The sum counts pairs distinguished by their first member. If the receiving boundary identifies some of the pairs, we must make the identification of Chapter 5 before counting there. This was the difference between 980 histories and 665 endpoints in Chapter 2.

Changing gear illustrates the problem we face as observers. We could be given the correct total at both boundaries and still be unable to reconstruct the two stretches of road. Recursive replacement concerns the unit carried to the enclosing comparison. Recovering an earlier distinction from what we kept is a separate mathematical problem.

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.2, 3.7 and 5.1, distinguishes definition from carry. [Addendum 171](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-171-what-counts-as-one-replacement.md), §§171.1–2, develops the five marks. [Addendum 172](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-172-what-does-multiplication-preserve.md), §§172.1–3, treats the conversion across a cut. [Addendum 214](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-214-what-must-occur-together.md) compares joint possibilities with completed substitutions.
