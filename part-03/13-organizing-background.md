# The Organizing Background {#sec-organizing-background}

Suppose I give you two records of a molecular switch. In each record the switch returns five times while a second switch returns ten times. Did the first switch operate as rapidly in one preparation as in the other?

If the second switch also changed its rate between preparations, I might have missed a considerable change in both. Exactly the same problem arises when I use the length of one structure to measure another. If both double, how would I find out?

We have arrived at the problem of a *reference*. Something in the enclosing world must preserve a comparison across the very changes we want to measure. R²D assigns this role to the organizing background. We can learn a great deal about the requirements on that background before we give any of our counts a physical unit.

## A change in the whole

Return to the eight places of Chapter 8. Four belong to the group on which I have my instrument. The other four can admit any arrangement that completes the required total $J$. At each boundary the reading is the number of heads. Call the local alternatives one head and two heads.

| Required total $J$ | Completions per one-head arrangement | Completions per two-head arrangement | Complete counts | Ratio, two to one |
|---:|---:|---:|:---:|---:|
| 2 | 4 | 1 | 16 and 6 | $3/8$ |
| 3 | 6 | 4 | 24 and 24 | $1$ |
| 4 | 4 | 6 | 16 and 36 | $9/4$ |

I have changed the selected total twice. The rule for reading a head has stayed fixed. The first row requires the four complementary places to supply one head or none. The last requires three or two. The four ways of placing one local head and the six ways of placing two enter every comparison unchanged.

There is a considerable difference between setting $J=4$ and finding four heads in a photograph. In the first case a change in one group requires a compatible change in the other if the total is to persist. In the second case we have yet to find out whether there is any such requirement. To distinguish them I would try to change the first group while holding the second fixed.

## What a background supplies

There are three questions we might now ask of the apparatus.

1. Which changes of the local switches can accompany which changes elsewhere?
2. Against which repeated event can we tally the switches' returns?
3. What interval of a physical standard does one such reference event span?

The table answers the first. It supplies neither a tally of actual returns nor the interval of a return. I could construct the table with switches a millimeter apart or a meter apart. Each count would be the same.

In the theory of realization, a background count can increase by a factor of two. Its logarithmic increment is then $\ln 2$. It is tempting to give a time to the doubling by counting how frequently some local switch recurs. Chapter 11 identified the missing comparison. We must establish how many of the specified enclosing recurrences have been completed during the returns we tallied. The local device can run throughout an interval in which the enclosing count we seek has yet to register a single completion.

Conversely, a reciprocal process can maintain an excellent reference without producing any net advance. A weight that rises and falls to its starting height can mark a cycle. The receiver must be able to distinguish one completed cycle from several if we wish to use it as a clock.

## The calibration we have already used

In Chapter 3 we met a reservoir with a very specific property. At equilibrium, keeping the volume and particle number of the reservoir fixed, its physical entropy satisfies

$$
\left(\frac{\partial S_{\mathrm{bath}}^{\mathrm{th}}}{\partial E_{\mathrm{bath}}}\right)_{V,N}=\frac{1}{T}.
$$ {#eq-bath-slope}

Insert $S_{\mathrm{bath}}^{\mathrm{th}}=k_B\ln W_{\mathrm{bath}}$. Over a range where the temperature is effectively constant, an increase of the reservoir count by a factor of two corresponds to an energy gain of $k_BT\ln 2$. At twice the temperature the same ratio corresponds to twice the energy. The reservoir counted here and the background count of Postulate 5 have different definitions. To identify the two doublings we would have to establish that they refer to the same alternatives and the same completed passage.

Temperature makes one energetic comparison possible. To turn $k_BT$ into a frequency we could divide by Planck's constant. The result has units of cycles per second. Which completion of the reservoir would we count to check that frequency? Dimensional analysis has left the experimental question open.

## What is still missing

In muscle we can independently vary the composition of the solution, the mechanical constraint and the temperature. A change of temperature need preserve neither the compatible binding alternatives nor the frequency of their realization. I would first want to establish which comparison survived the change. A ruler made from the same contracting muscle might miss the very shortening I am trying to measure.

We begin the construction of physical measures with a comparison we can make using only counts. Give me two copies of the four sites and tell me which readings in one copy agree with readings in the other. We can already say something about area and angle.

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), definitions of background count and Postulates 4–5. [Addendum 163](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-163-the-ruler-and-the-clock-across-the-horizons.md), §§163.1–2, distinguishes a change in the observing boundary from a change of reference within one comparison. [Addendum 185](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.md), §§185.8–9, gives the recovery test for a fixed observer. The four-in-eight calculation uses Chapter 8 and the thermal calibration uses Chapter 3.
