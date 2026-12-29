# Decision and Control {#sec-computation-and-decision}

A driver approaching a crossing can slow down before knowing whether a pedestrian intends to cross. Slowing can preserve the opportunity to stop if the pedestrian steps forward and to proceed if the pedestrian steps back. What distinction did the driver need in time to act?

Consider a simulated crossing in which the next picture of the pedestrian is the same after two different histories. In the first the pedestrian has been moving toward the curb, in the second away from it. Suppose a controller uses only that picture. I can test its ability to distinguish the histories by asking it to predict the direction of motion in the preceding second. I can test its ability to control the car by asking whether one of its available actions works in both cases.

These are different tests of the very same picture.

## The alternatives and the objective

Let $E$ index the admitted environmental cases, $A$ a finite list of commands and $O$ the outcomes. The enclosing comparison specifies the compatible triples,

$$
\Gamma\subseteq E\times A\times O.
$$ {#eq-decision-owner}

Let $\Gamma(e,a)$ contain all outcomes that occur in this relation with case $e$ and command $a$. Separately specify a goal $G\subseteq O$. Define the commands that guarantee it within the model by

$$
F(e)=\{a:\Gamma(e,a)\ne\varnothing,\ \Gamma(e,a)\subseteq G\}.
$$ {#eq-decision-robust}

If no continuation exists for a command, we cannot use the absence of a recorded failure as evidence of success. And an outcome that violates the goal can be physically possible. The fact that we want the weight to stay up has never made it impossible for a muscle to fatigue.

For a simple example let $A$ contain three commands $a,b,c$. The first case admits $a,b$ as successful and the second admits $b,c$. Each has a command that fails in the other. If all the instrument can tell us is that we have one of these cases, choosing $b$ still guarantees the goal. We cannot answer every question about the response to $a$ or $c$.

## How much does the instrument have to distinguish?

A controller using a reading $r(e)$ must issue the same deterministic command whenever it receives the same reading. Such a controller can guarantee the goal precisely when

$$
\bigcap_{e\in r^{-1}(z)} F(e)\ne\varnothing
\quad\text{for every }z\in r(E).
$$ {#eq-decision-intersection}

Any successful command at $z$ must belong to every set in the intersection. Conversely, choose one member of each nonempty intersection and we have the desired controller. In a finite model we can perform this test on the whole table.

Now allow a third case with successful commands $a,c$. Any two cases have a common solution. All three together have none. A controller that merges the first two cases can use $b$ there and $a$ in the third. Another can merge the last two and choose $c$ there. The smallest record for control need have no unique grouping. For prediction we could group equal rows of answers in Chapter 48. Here the possibility of sharing a command need not be transitive.

## An action that keeps a later comparison open

At a crossing some of the most important consequences of the first action concern what the controller can still do when the next observation arrives. For an initial action $a$ admitted in every case, let $r_a(e)$ give the later observation. Let $F_a(e)$ contain the responses that guarantee the desired end after $a$. Treat the case as including all relevant uncertainty before that observation. The condition is

$$
\forall z\in r_a(E),\qquad
\bigcap_{e\in r_a^{-1}(z)}F_a(e)\ne\varnothing .
$$ {#eq-decision-contingent}

In the following constructed comparison either initial action is possible. Each entry is the only successful subsequent response for that combination.

| Case | After $Y$ | After $G$ |
|:---:|:---:|:---:|
| $p$ | $a$ | $a$ |
| $q$ | $a$ | $b$ |
| $r$ | $b$ | $a$ |
| $s$ | $b$ | $b$ |

An instrument that distinguishes $\{p,q\}$ from $\{r,s\}$ supports a policy after $Y$. It cannot implement the required response after $G$. Replace the instrument with one distinguishing $\{p,r\}$ from $\{q,s\}$. Now only $G$ works.

Every initial action still has four successful continuations when the cases are considered separately. What changed was the correspondence between the successful responses and the distinctions available when a response was due.

## What can be learned from a history of successes?

Consider a machine that repeatedly completes groups of $M$ operations. In each completed group, $k$ operations take route $\alpha$ and the rest take route $\beta$. Let $T_k$ count completed groups of each composition. Total route counts are

$$
N_\alpha=\sum_k kT_k,\qquad N_\beta=\sum_k(M-k)T_k.
$$ {#eq-decision-aggregate}

With $M=2$, one group of each pure kind has the same totals as two mixed groups. If my objective requires one of each route in every group, the two histories differ on every trial. To evaluate control I must preserve the unit at which the objective was required to hold.

R²D makes a physical distinction here. The controller can run many simulations of an approaching pedestrian. The number of branches it generates is a count of operations in the controller. To identify the alternatives available at the crossing, we need the joint conditions under which the car and pedestrian can continue. Adding a branch to the simulation may correct a dangerous omission in our account of those conditions.

Suppose the car does slow. Could the same command have been issued by a system that had no memory of the preceding second? To determine what part the retained encounter played, we need a different comparison again.

## Sources and further reading {.unnumbered}

[Addendum 191](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-191-information-does-not-push.md) examines the organizing conditions available to an enclosed computational system. [Addendum 211](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-211-retained-closure-and-the-readability-of-consciousness.md), §§211.1–4, gives the crossing and the tests of retained use. The action tables in this chapter specify finite comparisons. Their guarantees apply to the stated alternatives and objective.
