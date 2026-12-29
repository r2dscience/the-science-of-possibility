# Life and Evolution {#sec-life-evolution}

When I study a protein in solution, I can ask what happens if I change the pH of its bath. If I study the same protein in a cell and change the pH of the surrounding solution, I have an additional measurement to make. What happened to the pH where the protein is?

A living system can retain some of the conditions that a protein requires. What I supplied in the first experiment as an external control has become, in the second, a physiological accomplishment.

## What a living system retains

The pump of Chapter 25 can maintain an internal activity difference while individual ions are exchanged. The protein that realizes the pump can in turn be replaced. The test of the replacement depends on the question. For maintenance of the gradient, a substitute with different molecular details could suffice. For the response to a particular inhibitor those details could decide the outcome.

It matters where I end the account of renewal. I can keep an isolated muscle active by supplying ATP and controlling its solution. In an organism, metabolism restores ATP from products of turnover. The organism acquires material and energy through exchanges with its environment. In a food chain sustained by photosynthesis we can follow a part of this dependence from muscle to glucose to sunlight. Each step changes which relationship is held fixed in explaining the one below it.

For an open system with specified boundary the thermodynamic entropy balance reads

$$
\frac{dS_{\mathrm{sys}}^{\mathrm{th}}}{dt}
=\dot S_{\mathrm{e}}+\dot S_{\mathrm{i}},\qquad \dot S_{\mathrm{i}}\geq0.
$$ {#eq-life-entropy}

Here $\dot S_{\mathrm{e}}$ is net entropy transfer into the system with heat and matter, and $\dot S_{\mathrm{i}}$ is internal production. A steady entropy can accompany continuing production and outward transfer. Two systems with the same budget could maintain entirely different internal relationships. To say what persists in a living system we need the physiological comparison as well.

## A minimum for another return

Take a simple constructed organism with two stages. At stage $X$ it needs at least two units of a resource to continue. At $Y$ it needs three. Suppose every amount above the respective threshold is viable and the step multiplies the available amount by a fixed positive factor $r$. Starting at four units and carrying three quarters forward succeeds. Starting at two and using the same factor fails.

For the step to work from *every* viable state of $X$, including the smallest, it must give $2r\geq3$. More generally let $V(X)$ be a nonempty set of viable positive resource levels and $d(X)$ its positive infimum in common units. If the same rule must preserve continuation across the whole domain, then

$$
rV(X)\subseteq V(Y)\quad\Longrightarrow\quad r\,d(X)\geq d(Y).
$$ {#eq-life-renewal}

Indeed, $d(Y)/r$ is a lower bound for $V(X)$. The conclusion can be insufficient if intermediate resource levels are forbidden. And the requirement that one rule work throughout the domain is stronger than the observation that a particular lineage survived one passage.

A return to stage $X$ may permit a decrease from three units back to two. The complete comparison includes both legs. Assigning a biological meaning to the resource and establishing its viable range are separate experimental tasks.

## What survives a population count?

Now give two inherited types, $a$ and $b$, ten local alternatives each. Imagine eight environmental conditions numbered 1 through 8. Each pairing of a local alternative with an admitted condition counts once. In the following constructed comparison every local alternative of a type admits the indicated conditions.

| Preparation | Conditions for $a$ | Conditions for $b$ | Complete counts $(a,b)$ |
|:---|:---|:---|:---|
| I | 1, 2 | 1 through 8 | $(20,80)$ |
| II | 1 through 8 | 1, 2 | $(80,20)$ |

A survey confined to conditions 1 and 2 can return identical records. Both types are viable in both preparations there. At condition 3 the predictions are opposite. Even a census without sampling error in the first two conditions would miss that distinction.

Now suppose both surveys begin with equal frequencies and record mean reproductive contributions of two for $a$ and three for $b$. For a discrete generation with faithful transmission, tracking only differential reproduction, let $x_i$ be the initial frequency and $w_i$ the corresponding reproductive weight. With positive total contribution the update is

$$
x_i'=\frac{x_i w_i}{\sum_j x_jw_j}.
$$ {#eq-life-selection}

The new frequencies are $2/5$ and $3/5$ in both surveys. For positive terms, division cancels the common total and gives

$$
\ln\frac{x_b'}{x_a'}-\ln\frac{x_b}{x_a}=\ln\frac{w_b}{w_a}.
$$ {#eq-life-selection-odds}

The change in log odds is $\ln(3/2)$ in both cases. The complete ratios across the eight conditions were four and one quarter. They answer a question about the range of viable combinations. To convert that range into expected offspring would require, at a minimum, an account of which conditions are encountered and what reproduction each admits.

## A prediction beyond the survey

I would separate three records. One indicates what is inherited. A second establishes the range of conditions under which a specified developmental or physiological function can be renewed. A third measures reproductive output under an independently specified pattern of exposure. A useful test would predict the response to a change in exposure before counting the next generation.

The R²D proposal is that the enclosing relationship defines viability even where the population has yet to realize a particular combination. An organism can also change that relationship for its descendants. A retained distinction may concern the environment they enter as well as the material transmitted to them.

We began with one molecular return and ended with a generation. In each case I had to specify the comparison under which a change counted as a return. In mechanics we often begin by taking for granted that we can follow the same body from one position to another. What must be preserved to make that comparison possible?

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.9–3.10 and 4.6–4.7, and [Addendum 214](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-214-what-must-occur-together.md), §§214.4–5, distinguish compatible and realized returns. [Addendum 228](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-228-what-must-a-return-renew.md), Theorem 228.1, gives the continuation bound. Its use here as a resource comparison and the two ecological preparations are illustrative applications. The population update concerns selection in one specified generation.
