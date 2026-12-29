# The Observational Inversion

Suppose we block one myosin transition and the muscle stops shortening. We remove the block and shortening resumes. With suitable controls we have a good argument that the transition is necessary under the conditions of our experiment. Have we learned what determined whether the muscle shortened, held its length or was stretched?

To investigate a muscle I start with something I can measure. I change the load and record the movement. I change the solution and record the spectrum. From these observations I try to reconstruct the relationship among the load, the chemistry and the molecular populations. In this order of discovery, the observations come first.

In the order of explanation proposed by R²D, the relationship comes first. The muscle, the load and the chemical conditions define a common mechanical and chemical comparison in which a molecular transition can participate. What the transition accomplishes depends on that comparison.

I call it the *observational inversion* when we mistake the order in which we discover a relationship for the order in which it organizes what we observe. It is easy to make precisely when an experiment succeeds. Having found a change through which the work of the muscle becomes visible, we give that change responsibility for determining what work the whole muscle can do.

There are two questions here, and we can settle one of them with four sites. Can a complete inventory of the local alternatives determine which of two classes has more ways of being realized in the whole? What, in the R²D account, determines that difference?

For the first question I will give you considerably more than any spectrometer has ever given me. You will know every local arrangement, the identity of every occupied site, and exactly how many arrangements belong to each class.

<!--page-->

## Four against six

Keep just the arrangements with one attachment, class $a$, and two attachments, class $b$. Their local counts are $W(a)=4$ and $W(b)=6$. Give each arrangement a place beside it for a mark. A complete realization consists of the arrangement together with one permitted mark.

In the first enclosure every arrangement takes a single mark. In the second each one-attachment arrangement admits three different marks and each two-attachment arrangement admits two. In the third the corresponding choices are four and one. You could construct all three comparisons with the same ten cards by changing the holes through which each card can be fastened to a board.

![Each column stands for one local arrangement. Each dot is one admitted combination of that arrangement and a mark. Reading the columns alone gives four and six in every enclosure. Counting the dots gives three different comparisons.](figures/completions.png)

In each of these examples every member of class $i$ admits the same number of marks, $e(i)$. The complete count $\Theta(i)$ in the specified enclosure is

$$
\Theta(a)=W(a)e(a),\qquad \Theta(b)=W(b)e(b).
$$ {#eq-extension}

If two arrangements in one class admit different numbers of marks, add the individual counts instead. The mark sets can overlap, since the arrangement remains part of each complete pair.

We have kept every local arrangement available. The difference $\Theta(b)-\Theta(a)$ has gone from $+2$ through zero to $-10$. I will call its sign the direction of *support* in this comparison. No card has moved.

<!--page-->

## How much more would we need to know?

Suppose I give you one additional measurement. There are 22 complete realizations. Does that settle the direction?

The third enclosure has 22. It admits sixteen realizations with one attachment and six with two. Give each arrangement in $a$ just one mark and each in $b$ three. The answer is again 22, now divided into four and eighteen. Even the size of the whole, added to a complete inventory of the local alternatives, leaves the direction undecided.

For positive extension counts the condition for $b$ to have greater support is simply $e(b)/e(a)>2/3$. Equality gives a tie. It suffices to measure whether this ratio lies below, at or above the threshold. For example, even without knowing the total, learning that every member of $b$ has at least as many extensions as every member of $a$ would decide the comparison in favor of $b$.

The reasoning has a general form. A record is sufficient for a specified answer exactly when every case that gives the same record gives the same answer. Necessity follows because a rule applied to a single input must give a single result. For sufficiency, take any attainable record and assign it the answer given by any case that produces it. Agreement makes the choice immaterial.

This is a test for recovery. Our two enclosures with 22 realizations fail it. A finer measurement of the *same four sites* cannot help. We have specified all four sites down to the last attachment.

The R²D causal proposal goes further. It gives organizing priority to the compatibility that determines which complete realizations the sites can enter. The finite calculation establishes exactly where the local explanation runs out. The proposal tells us where to look next. In muscle that distinction directs attention to the relationship between a switch and the mechanical receiver it shares with the other switches.

<!--page-->

## What the reservoir contributes

A familiar calculation in statistical mechanics gives the marks a physical meaning. A small system exchanges energy with a reservoir. Assume that energies add, that the interaction energy is negligible at the resolution used, and that the combined energy has a fixed value $E$.

There are $g_i$ distinguishable states of the small system at energy $E_i$. Each can be paired with every reservoir state at the remaining energy, $E-E_i$. If $W_R$ counts those states, the exact count under these assumptions is

$$
W_{\mathrm{total}}(i)=g_i W_R(E-E_i).
$$ {#eq-reservoir}

The second factor can vary by many orders of magnitude even when two neighboring levels have the same $g_i$. Under equal weighting of the combined states, the probability of a level is its combined count divided by the sum of those counts.

For a large reservoir with nearly constant temperature over the energies exchanged, the slope of $\ln W_R$ with respect to reservoir energy is approximately $1/(k_BT)$. To first order, $\ln W_R(E-E_i)$ differs from a common constant by $-E_i/(k_BT)$. The constant cancels on normalization. In this canonical approximation,

$$
p_i=\frac{g_i e^{-E_i/(k_BT)}}{\sum_j g_j e^{-E_j/(k_BT)}}.
$$ {#eq-canonical}

We have written the answer entirely in terms of the small system and a temperature. The reservoir that supplied the compatible count has all but disappeared from the notation.

R²D calls the reassignment of organizing agency to a readable consequence *epiphenomenological projection*, abbreviated EP. We can use the compact expression above with complete confidence within its domain. The projection error would enter if, because the reservoir states had disappeared from the expression, we credited the isolated levels with determining their own thermal populations.

One more choice entered this calculation almost unnoticed. We gave every combined state equal weight. What exactly did we count once?

<!--sources-->

## Sources and further reading {.unnumbered}

[R²D Addendum 105](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-105-the-observational-inversion.md) develops the observational inversion. [Canon, Part I, §5](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/canon/part-i.md) distinguishes a limit on what a boundary can resolve from EP projection. [Addendum 188](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-188-what-counting-cannot-identify.md) treats identification by counting, and [Addendum 234](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-234-physical-realization-is-constrained-by-mathematical-compatibility.md), §234.1, gives the response criterion. For the thermal comparison, the derivative used here follows from the microcanonical definition of temperature, $1/T=(\partial S_{\mathrm{phys}}/\partial E)_{V,N}$.
