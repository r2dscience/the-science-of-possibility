# Biological Function {#sec-biological-function}

A membrane separates two solutions. A protein in the membrane opens, closes and returns to its original conformation. I can count a thousand such returns and still have a very elementary question about transport. On which side of the membrane did the solute accumulate?

To answer, I need a comparison that survives the protein’s return. To explain continued transport, I need to know what keeps the two sides different as solute passes between them.

## Which side receives the solute?

Choose transfer from compartment 1 to compartment 2 as positive. Give each compartment an activity $a_i$ of the solute and an electrical potential $\psi_i$ measured against a common reference. For the same chemical standard state on both sides, the molar free-energy change of transferring a solute of charge number $z$ is

$$
\Delta\widetilde\mu=RT\ln\frac{a_2}{a_1}+z\mathcal F(\psi_2-\psi_1).
$$ {#eq-function-electrochemical}

Here $\mathcal F$ is the Faraday constant. Take a singly charged positive ion and set $a_2/a_1=2$. The chemical contribution opposes the specified transfer. Change only the potential difference. The following are values for an ideal comparison at constant temperature.

| Electrical contribution | Total change per mole | Passive direction favored |
|:---|:---|:---|
| $0$ | $RT\ln2$ | Toward 1 |
| $-RT\ln2$ | $0$ | Neither |
| $-2RT\ln2$ | $-RT\ln2$ | Toward 2 |

The ion can move toward the higher activity. What reversed was the complete comparison across the membrane. Counting openings of the channel could miss the reversal entirely. Even at balance we can have exchanges in both directions.

The direction in the table concerns transfer through a passive pathway selective for that ion. How much crosses during an opening depends on the available pathway and the time for which it remains open. How much *accumulates* depends also on the other pathways in and out of the compartment.

## A molecular return and a transport occurrence

Couple the transfer of $n$ ions to one ATP hydrolysis. Write $\Delta G_{\mathrm{ATP}}^{\mathrm{th}}$ for the molar Gibbs energy of hydrolysis at the chosen activities. In an ideal cycle with the transporter restored, with no other coupled exchanges, the Gibbs energy per mole of cycles is

$$
\Delta G_{\mathrm{cyc}}^{\mathrm{th}}=\Delta G_{\mathrm{ATP}}^{\mathrm{th}}+n\Delta\widetilde\mu.
$$ {#eq-function-pump}

A negative hydrolysis term can sustain an uphill transfer. At ideal reversible balance the positive cost of transport equals the chemical availability. To test the proposed coupling I would measure the two fluxes independently. If every forward turn hydrolyzes one ATP and transfers exactly $n$ ions, and the reverse turn undoes both changes, the net fluxes through the pump have ratio $n$ whenever the net chemical flux is nonzero.

Take ten forward returns with two ions transferred per return. Twenty ions have crossed. If twenty come back through another channel, the inventory on each side is restored. A comparison of the two final inventories would agree with an experiment in which the pump had never turned. Chemical consumption and gross transfer distinguish them.

Now let the physiological task be to maintain a concentration difference in a leaky membrane. The very cancellation that makes the net inventory change zero can be the measured success of the pump. The enclosing requirement gives a different meaning to the same twenty transfers.

## Which part of a heartbeat returns?

Move the comparison up a scale. Imagine a ventricle filling at a low pressure $p_L$ and ejecting at a higher pressure $p_H$. Let the cavity volume increase by $\Delta V>0$ on filling and decrease by the same amount on ejection. For this rectangular model the valves allow one direction of flow on each branch.

| Branch | Volume change | Work delivered by the chamber wall to the fluid |
|:---|---:|---:|
| Filling | $+\Delta V$ | $-p_L\Delta V$ |
| Raising pressure at fixed volume | $0$ | $0$ |
| Ejection | $-\Delta V$ | $+p_H\Delta V$ |
| Lowering pressure at fixed volume | $0$ | $0$ |

With positive work assigned to compression of the fluid, the general loop and its rectangular value are

$$
W_{\mathrm{stroke}}=-\oint p\,dV,\qquad
W_{\mathrm{rect}}=(p_H-p_L)\Delta V.
$$ {#eq-function-pv}

In Chapter 1 we counted work done *by* an expanding gas. Here we count work done *on* the fluid. The sign changes with the receiver. A pressure difference in pascals times a volume in cubic meters gives joules.

The ventricle can end the beat at its initial pressure and volume. A volume $\Delta V$ has gone forward through the outlet. How confidently could we infer that forward volume from the loop alone?

Suppose a second outlet allows a fraction of the ejected volume to return toward the filling side. Keep the same pressure and volume history in our model. If a quarter goes back, the work integral is unchanged and the useful forward volume is $3\Delta V/4$. A flow measurement at the intended outlet distinguishes the two cases. The loop has retained enough for the work calculation and lost the destination of part of the flow.

## The next beat

A completed beat requires a further comparison before it can count as one of a sustained series. The chamber must refill. The pressure difference against which it empties depends on the vessels and their contents. The contractile tissue needs chemical renewal. Measuring stroke work establishes none of these conditions for the next beat.

This is what I mean by *biological function*. A retained structure can undergo a succession of changes. The enclosing organization determines which of those passages count together as the accomplishment of a particular task. A protein can return, a compartment can preserve a gradient and a circulation can deliver fluid, each with its own criterion for one occurrence.

An organism can retain some of the conditions under which its proteins work. Which changes can it tolerate while preserving that capacity?

## Sources and further reading {.unnumbered}

[Canon, Part II](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-ii.md), Chapters 10 and 16, develops coupling and biological function. [Addendum 165](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md), §165.12, compares muscle and the ventricular loop. [Addendum 171](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-171-what-counts-as-one-replacement.md), §171.1, and [Addendum 228](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-228-what-must-a-return-renew.md), §§228.3–4, distinguish a return, its enclosing consequence and the requirements for another return.
