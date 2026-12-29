# The Quantum Horizon {#sec-quantum-horizon}

If I give you a spectrum and a more accurate frequency standard, you can improve my estimate of the separation between two lines. Can you tell me, with the same improvement in accuracy, which individual return contributed to the first line?

Before asking what our spectrometer can do, we need to know whether the two questions require the same record. In muscle I can change the location of a spin probe and ask about another part of a myosin molecule. That is an additional experiment. I have to specify how the new comparison belongs with the old one. What could we learn if we kept the original experiment fixed and made its readings arbitrarily precise?

## A record with no missing entries

Give a receiver two distinguishable inputs, $A$ and $B$, and a clock. In one interval the receiver registers exactly four returns. It retains their times, the total from each input, the setting of the apparatus and the clock calibration. It has no channel for identifying an input at a particular time.

Suppose that either input can supply any of the returns and that the receiver reports two from each. Here are two complete preparations. Times are in units of the same clock interval divided by four.

| Preparation | Time 1 | Time 2 | Time 3 | Time 4 | Totals $(A,B)$ |
|:---|:---:|:---:|:---:|:---:|:---:|
| First | $A$ | $A$ | $B$ | $B$ | $(2,2)$ |
| Second | $A$ | $B$ | $A$ | $B$ | $(2,2)$ |

Let the receiver also compute a spectrum from the unmarked train of four identical pulses. The pulse train agrees point by point, so its complete spectrum agrees too. Even the spectrum together with both totals and the exact times leaves a question unanswered. Did the first two returns have a common source?

There are six possible assignments of two $A$’s to these times. Two have a common source for the first pair, and four have different sources. The loss concerns the correspondence between source and return. Both sets of labels are available to us separately.

Now change the preparation. Couple the inputs so that they must alternate. The same record admits two assignments. We still cannot identify the first source. We can nevertheless be certain that the first two sources differ. Alternatively, leave all six assignments admissible and supply a single retained mark of agreement for the first two. Again the question can be answered.

One solution changed the possibilities. The other changed what the receiver kept.

## What a horizon assertion requires

Let $\mathfrak H_J$ contain the admissible joint preparations. Write $q_Q(h)$ for everything that survives at the receiving boundary in preparation $h$, including any independently available references. A proposed answer $F$ is recoverable precisely when

$$
q_Q(h)=q_Q(h')\quad\Longrightarrow\quad F(h)=F(h')
\qquad(h,h'\in\mathfrak H_J).
$$ {#eq-quantum-fiber}

This is the criterion of Chapter 7. Here we have applied it twice to the same preparations. It succeeds for the count per calibrated interval. It fails for agreement of the sources of the first two pulses. If the receiver had also preserved the separate time series from the two inputs, our example would fail as a demonstration of loss. A horizon claim has to survive an inventory of *all* the readings.

In R²D the *quantum horizon* is the limit at which a recurrence remains readable relative to the observing background while a corresponding subordinate distinction can no longer be recovered with it. The receiving boundary defines what counts as a return. The subordinate identities that can replace one another in realizing that return need have no separate representatives in the receiving count.

The construction used named sources so that we could check a proposed answer against a known assignment. In an atom the preliminary question is whether a proposed subordinate identity is defined at all. For example, a frequency difference supplies no criterion for which path an individually named electron traversed between two specified levels. To assert that a trajectory has been lost one would first have to supply an admissible family of such trajectories. The calculation above gives us no reason to put them there.

## Reading a recurrence

If a reference interval has duration $\tau_\Phi$ and $r$ periods are resolved in it, the frequency is $f=r/\tau_\Phi$. We can also estimate frequency by comparing phase across several such intervals. Hertz enter by way of the reference. The occurrence count $\nu$, the possible count $W$ and the structural occupancy $c_i$ answer other questions.

Suppose that a particular recurrence class admits occupancies $0,1,2,\ldots$. A reading of two can be exact even when no further question of which two has a distinct answer. The class could instead admit only zero and one. Both rules use integers. The loss of a subordinate distinction leaves the choice between these rules open.

This is why I begin the quantum comparison with a cavity in thermal equilibrium. In it we can change the temperature while retaining a frequency standard. We can compare the energy assigned to a given band with the number of recurrence classes in that band. We can even ask whether the occupancy of the same class can be repeated.

The most informative observation will be a change in a spectrum when the frequency under examination has stayed exactly where we put it.

## Sources and further reading {.unnumbered}

[Addendum 185](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.md), §§185.8–9, gives the recovery test and names the two surviving readings. The four-return construction applies that test to a specified receiver. [Canon, Part III](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-iii.md), §§4.21–27 and 5.12–20, develops the physical interpretation for thermal radiation and spectroscopy.
