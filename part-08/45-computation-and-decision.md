# Computation and Decision {#sec-computation-and-decision}

**A world model reads possibilities; it does not originate them.** R²D distinguishes the model’s generated branches from the enclosing alternatives they represent. A controller can be perfectly deterministic under its goal and effective read even though that read does not determine the complete enclosing outcome. The novel application is the boundary-owned organization of admissibility, not the rediscovery of robust decision rules.

## A system that reads possibility

The muscle ensemble of Chapter 21 responds to enclosing chemical and mechanical compatibility. It need not explicitly calculate that compatibility. A controller differs in an important respect: it can retain a representation of some enclosing distinctions and use that representation to constrain subsequent action. Autonomous driving provides a familiar physical example. A vehicle observes its surroundings, represents possible continuations, and selects a command compatible with a specified objective.

The road, neighboring vehicles and their physical conditions already define the possible joint continuations. A world model attempts to represent them. Generating an additional simulated branch does not create a physical possibility. An omitted branch may nevertheless remain physically admitted, and an invented branch may be inadmissible. R²D therefore separates the enclosing possibility domain, its computational read, and the locally realized command.

The goal of a controller also deserves a separate definition. Avoiding a collision is a requirement imposed on the controller's admissible operation, not a law declaring that collisions are physically impossible. An engineered goal is not automatically the R²D retention coordinate. To identify an engineered operation with canonical $P$, $R$ or $A$ requires a distinct native count and physical realization mapping.

## A finite one-stage decision

Let $E$ denote admitted environmental alternatives, $A$ a finite repertoire of actions, and $O$ a set of outcomes. The enclosing relation is

$$
\Gamma\subseteq E\times A\times O.
$$ {#eq-decision-owner}

Let $G\subseteq O$ be the goal-compatible outcomes. For each $e\in E$, write $\Gamma(e,a)=\{o:(e,a,o)\in\Gamma\}$. Define the robust action set

$$
F(e)=\{a:\Gamma(e,a)\ne\varnothing,\ \Gamma(e,a)\subseteq G\}.
$$ {#eq-decision-robust}

Nonemptiness prevents an impossible action from qualifying as safe merely because no unsafe outcome was listed. The universal condition says that every admitted outcome of the selected action must satisfy the specified goal. This is one precise decision criterion; other applications may choose a risk-sensitive objective rather than a guarantee.

Suppose the controller reads an observation $r(e)$ rather than the full environmental record. A deterministic policy $f$ assigns an action to each readable observation. A policy guaranteeing the goal exists if and only if

$$
\bigcap_{e\in r^{-1}(z)}F(e)\ne\varnothing
\quad\text{for every }z\in r(E).
$$ {#eq-decision-intersection}

The proof is immediate in both directions. A valid policy must choose the same action for every alternative sharing a readable observation, so the action lies in the intersection. Conversely, choosing any member of each nonempty intersection defines a valid policy. Neither a stochastic transition kernel nor an objective function to maximize is needed for this existence theorem.

Consider a two-alternative laboratory controller. In $e_1$ only action $a$ satisfies the goal, and in $e_2$ only action $b$ does. An observation merging the alternatives cannot support a robust policy. A refined observation distinguishing them can. Adding the missing sensor distinction does not add a new physical possibility: it makes a relevant preexisting compatibility distinction available to the controller.

[Figure 45.1 placeholder — two environments with incompatible safe actions, first mapped to one observation and then to two distinguishable observations. Show the empty and nonempty intersections.]

## Contingent realization rather than a single predicted trajectory

A model’s predicted path is not an occupied future. A complete contingent comparison determines which responses are admissible under all alternatives indistinguishable to the controller.

A useful controller must frequently commit to an initial action before it obtains a later observation. Let the initial action be $a$, and let $F_a(e)$ be the set of later responses that complete the desired goal under admitted environment $e$ after that action. Let $r_a$ describe what can be observed at the later decision boundary. The initial action is viable exactly when all relevant environmental alternatives admit the initial operation and

$$
\forall z\in r_a(E),\quad \bigcap_{e\in r_a^{-1}(z)}F_a(e)\ne\varnothing.
$$ {#eq-decision-contingent}

This criterion includes the information available when the later response is actually selected. It is stronger than counting how many full action–environment–response triples satisfy the goal. The following construction makes that difference exact. Assume both initial actions are admitted in all four environments and the listed response is the only safe one for its initial action and environment.

| Environment | Safe response after initial $Y$ | Safe response after initial $G$ |
|---|---|---|
| $p$ | $a$ | $a$ |
| $q$ | $a$ | $b$ |
| $r$ | $b$ | $a$ |
| $s$ | $b$ | $b$ |

A controller distinguishing only the classes $\{p,q\}$ and $\{r,s\}$ has a viable contingent strategy after $Y$ but none after $G$. A controller distinguishing $\{p,r\}$ and $\{q,s\}$ has the opposite result. Both face the same complete response table and the same four goal-compatible triples per initial action. Their different observation partitions determine opposite unique viable initial actions.

The construction captures the essential result of Addendum 123. Even perfect knowledge of the number of individually feasible continuations cannot replace the complete joint compatibility and the controller's operative readability. A branch can be viable when considered in isolation but not implementable as a policy if its required response depends on an unreadable distinction.

[Figure 45.2 placeholder — four environmental records arranged as a square; show horizontal and vertical sensor partitions and the resulting opposite contingent initial decisions.]

## Deterministic decisions are not deterministic nature

If exactly one initial action is viable and a controller implements the robust criterion, its action is determined in that comparison. This is a precise result about selection within a declared goal and read. It does not establish that all physical occurrences follow a universally deterministic microscopic trajectory. A physical system can admit many complete possibilities, and the existence of a policy is not a guarantee that the controller realizes it faithfully.

The distinction is familiar from Part II. The native landscape defines possible multiplicities; occurrence counts describe realizations; occupancy can respond to enclosing retention. Addenda 124–125 extend this distinction to competing completed closure modes. If a boundary admits configurations of $M$ completed closures, with $k$ of type $\alpha$, let $T_k$ be the measured or specified number of completed recurrences of whole configurations. Their aggregate recurrence counts satisfy

$$
N_\alpha=\sum_k kT_k,\qquad N_\beta=\sum_k(M-k)T_k.
$$ {#eq-decision-aggregate}

This identity follows by counting contributions within each completed recurrence. It is not a relation between possible multiplicities and completed physical rates. Only under an explicit correspondence between $T_k$ and realized state-occurrence counts, together with proportional realization where justified, can the native distribution estimate the aggregate closure ratio. Equal state multiplicities alone can coexist with different completed recurrence statistics.

A Markov representation, likewise, may summarize observed transition frequencies. It can make useful predictions for an appropriate system and resolution. But the existence of such a representation does not establish that a stochastic matrix is the primitive source of the physical alternatives. Its states, transitions and normalization first require a domain. Independence from earlier records must be justified if the projected process is claimed to be Markovian.

## The significance for world models

A model-based controller can be evaluated at several distinct levels. Does its representation preserve the relevant enclosing compatibility? Does its read distinguish the alternatives requiring different responses? Does it calculate an appropriate policy with available computational resources? Does the physical apparatus execute the command and realize the intended local operation? Does the complete enclosing outcome satisfy the goal?

A successful answer to one question does not automatically answer the others. This is why an intervention changing sensor resolution while holding the environment and controller repertoire fixed is a useful test. Under a declared finite relation the decision theorem predicts exactly which robust policies remain admissible. A second experiment could hold the sensor and action repertoire fixed while changing the environmental compatibility. The consequent reversal of viable action is analogous to the enclosing-reversal experiment with coins, but a policy selection must not be mislabeled a physical occupancy measurement.

The controller is consequential because it can realize different actions within its enclosing world. Its use of a retained representation does not confer independence from that world. We can now formulate a proposed operational criterion for consciousness that makes precisely this dependence explicit.

**Canon reading:** Part I; Addenda 108 and 120–125, especially Addendum 123's contingent decision criterion and Addendum 125's separation of occurrence from completed recurrence. Standard correspondences include partially observable control and robust viability; the finite theorem does not require a stochastic model.
