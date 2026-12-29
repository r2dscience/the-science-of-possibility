# Possibility Before Probability

One place can be occupied in three different ways. The place beside it can be occupied in only one. I have put the same mark in each. Can you tell me which is which?

Arrange four places in a ring. The mark I used is permissible at every place. A place can admit as many as two additional marks. The figure shows two possible enclosures of the same occupied record. A filled circle shows the mark present. Each open circle stands for one further alternative that could replace it.

![The two enclosures agree on all four occupied marks. In A the number of admitted marks falls from three to one between places 0 and 1. In B it rises from one to three.](figures/ring.png)

Allow me to give you a much better instrument. Point it at any two neighboring places and it will tell you how many individual alternatives they admit altogether. It counts a mark at one place separately from a mark at the other. It can even detect alternatives that have never been occupied.

Point it at places 0 and 1. The answer is four. Move it to 1 and 2, to 2 and 3, and finally to 3 and 0. Each time it reads four. You have measured every adjacent pair exactly and you still cannot tell me whether the possibilities increase or decrease as you go from 0 to 1.

Which comparison would you make next?

<!--page-->

## Which measurement settles the question?

Write $t$ for the number of alternatives at place 0. Since the first pair admits four, place 1 must admit $4-t$. The next pair gives $t$ at place 2. Continue around the ring and you find

$$
(t,\ 4-t,\ t,\ 4-t).
$$

Every place is occupied, so every count is positive. There are just three solutions. Even the possibility of no change in count between neighbors has survived all our measurements.

| Alternatives at places 0, 1, 2, 3 | Total at 0, 1, 2 | From 0 to 1 |
|:---:|---:|:---|
| $(1,3,1,3)$ | 5 | Increase |
| $(2,2,2,2)$ | 6 | No change |
| $(3,1,3,1)$ | 7 | Decrease |

Widen the instrument to include a third place. The total is $4+t$. This one reading recovers all four counts. Widen it again to include the whole ring and you have lost the distinction. Each enclosure admits eight individual alternatives in all.

Why did three places work so well? Each pair contains one gain and one compensating loss as $t$ varies. The third place leaves one contribution uncompensated. We can read a difference at that scale that disappears both in the adjacent pairs and in the whole.

In a laboratory the difficult part would be building the instrument. If an alternative has never appeared, waiting a little longer may give us another example of the mark we have already seen. We could instead attempt specified substitutions, establish which preserve the place and check that our procedure has left its conditions of admission intact. A failed attempt alone cannot tell us that the substitution is impossible.

We can now give a precise meaning to *before*. For a fixed enclosure, we can erase every occupied mark and still ask which substitutions the places admit. Their alternatives were defined before any of them appeared. If occupation itself changes those alternatives, we have a new enclosure to compare with the first.

<!--page-->

## What receives equal weight?

Possibility counts the alternatives a class admits. An occurrence count records how many realizations have taken place. Occupancy describes the realized distribution at the boundary under study. A single attachment site may admit three distinguishable modes of binding, have been occupied a hundred times, and be empty now. Each answer refers to a different measurement.

Suppose we give every admitted member of a finite domain equal weight. For a partition of that nonempty domain the normalized count of class $i$ is

$$
q(i)=\frac{W(i)}{\sum_j W(j)}.
$$ {#eq-normalization}

In the four-site muscle, six of the sixteen assignments have two attachments. Restrict the comparison to one and two attachments and the same six are now six of ten. If the units receiving equal weight are complete pairs of an arrangement and a compatible mark, Chapter 3 gives us

$$
q_{\mathrm{joint}}(i)=\frac{\Theta(i)}{\sum_j\Theta(j)}
=\frac{W(i)e(i)}{\sum_j W(j)e(j)}.
$$ {#eq-joint-normalization}

Across the first three enclosures the share of two-attachment pairs is successively $6/10$, $12/24$ and $6/22$. The six local arrangements have stayed exactly where we left them.

For positive counts the common denominator cancels when we compare shares. The logarithm separates the two contributions,

$$
L_{ba}=\ln\frac{\Theta(b)}{\Theta(a)}
=\ln\frac{W(b)}{W(a)}+\ln\frac{e(b)}{e(a)}.
$$ {#eq-log-ratio}

The local contribution is always $\ln(6/4)$. The second term can cancel or outweigh it. This identity holds whether we ever select a pair or leave the board untouched.

To read a normalized count as the probability of an experimental outcome we need to know how the outcomes are sampled. Even the instruction to choose equally can leave the answer undecided.

<!--page-->

## Two experiments with the same twenty outcomes

Write a word of six letters using three $A$’s and three $B$’s. Do the last two letters differ?

First put all twenty possible words on separate cards and draw one uniformly. For unlike endings we must have two of each letter in the first four places. There are six ways to do that and two ways to finish. Twelve of the twenty words have unlike endings. They are in the majority.

Now write the word one letter at a time. Whenever both letters are still available, choose between them with equal probability, independently of previous choices. Once either letter has appeared three times, fill the remaining places with the other letter. Every one of the same twenty words can still occur.

Five fair binary choices suffice. Prepare all five in advance and ignore those that go unused. There are 32 equally weighted inputs. Four of them begin with $AAA$. Each produces $AAABBB$, since the last two choices are ignored. A word with unlike endings, on the other hand, uses all five choices. Its first four entries contain two of each letter and its fifth determines the order of the last two. Each such word has exactly one input. The twelve words with unlike endings now account for $12/32$ of the inputs. They are in the minority.

Boltzmann’s two rows give a second opportunity to try the distinction. Choose an initial labeled arrangement and a recipient uniformly. The probability that the recipient starts at zero is $420/980=3/7$ in either row. Choose uniformly among distinct endpoints from a known row instead. The share reached by that branch is $105/665=3/19$ for row 9 and $210/665=6/19$ for row 11.

In each experiment the instruction to give equal weight was honored. The result depended on what we had undertaken to count once.

<!--page-->

## Can every attachment be replaced?

The question I asked about the four sites in Chapter 1 concerned two endpoints. I left out the interval between them. In going from $1100$ to $1010$, attaching first gives an intermediate count of three. Releasing first gives one. The difference matters if two attachments are needed to hold a weight.

Now replace both attachments. A load is supported initially at sites 1 and 2. At the end it is supported at sites 3 and 4. Require at least two attachments at every stage. For this counting experiment any two suffice, and only one site changes at a time. Each site changes exactly once.

| Order of changes | Successive arrangements | Fewest attached |
|:---|:---|---:|
| Attach twice, release twice | $1100,\ 1110,\ 1111,\ 0111,\ 0011$ | 2 |
| Alternate, attach first | $1100,\ 1110,\ 0110,\ 0111,\ 0011$ | 2 |
| Release first | $1100,\ 0100,\ 0110,\ 0111,\ 0011$ | 1 |

There are $4!=24$ orders of the four changes. Which of them preserve support?

The first change must be an attachment. If the second is also an attachment, the two releases can follow. If the second is a release, the third must be an attachment. That exhausts the possibilities. For each of the two permissible patterns we can attach at sites 3 and 4 in either order and release at sites 1 and 2 in either order. We have $2\cdot2\cdot2=8$ compatible passages.

*Every original attachment has been replaced. The load need never have lost its support.*

The requirement of two attachments was given to us. It is a deliberately simple condition for this example. The experiments with phosphate explain why I would hesitate to use that condition as an equation of state for a real muscle. What survives the simplification is the difference between admitting both endpoints and admitting a passage that connects them.

<!--page-->

## One lift

Return to the weight I was holding at the beginning of this book. Set two marks on a scale beside it. Count one lift when the weight makes a passage from the lower mark to the upper one. Require a return to the lower mark before we begin another count.

A long series of molecular cycles can take place with the weight halfway up. Once the weight reaches the upper mark, two passages that took different times and involved different sequences of attachments can each count as one lift. If the question concerns the work done against a constant load, the same distance and the same load also give the same work. If it concerns the mean power during the lift, we had better keep the times.

We can erase the marks on the scale. The weight can still rise. The scale allowed us to distinguish a passage. The muscle had to sustain a mechanical relationship to the load throughout that passage, including the intervals in which one group of attachments gave way to another. This is the physical content of the question with which we began.

In the four-site example there were twenty-four ways to get from the initial attachments to the final ones, changing each site once. Only eight kept the load supported. We had to know what the load required to distinguish the eight, even if we never observed a single exchange. That is the sense in which R²D gives the enclosing relationship priority.

I use *recursive replacement* for the passage from the many subordinate ways of realizing a specified whole to the One that replaces them in an enclosing count. We can count a lift as one occurrence in a set of exercises. We can also ask how much chemistry was required to sustain the set. A tally of lifts alone cannot tell us.

I began by asking what you would need to know about the molecules to count one lift. Even a record of every exchange leaves you with a question about the weight. And you could count the lift perfectly well without knowing which myosin head attached first.

How does the world in which the switches recur define the One that replaces them? That is where Part II begins.

<!--sources-->

## Sources and further reading {.unnumbered}

[R²D Addendum 233](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-233-mathematics-before-occupancy.md), §§233.1–3 and 233.7, gives the four-place comparison and the six-place reversal. [Addendum 171](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-171-what-counts-as-one-replacement.md), §171.1, distinguishes a local return from an enclosing occurrence. [Canon, Part I, §§3.3–3.6](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/canon/part-i.md) develops the separate roles of multiplicity, occurrence and occupancy. The [Lean proof guide](https://github.com/r2dscience/r2d-lean/blob/b4c0b7cea0765cf9919b49a9d161602fab50e994/Addenda233-235/PROOFS.md) covers Addenda 233–235. The four-site support example is developed here and enumerated in the companion code.
