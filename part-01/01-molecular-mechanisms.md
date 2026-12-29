# What Determines the Force of a Muscle?

Cover the force record. I will show you what happened to the myosin in an active muscle as we changed the solution bathing it. Can you tell me which solution allowed the muscle to exert the greater force?

We held the muscle at a fixed length, the condition physiologists call *isometric*. A force transducer measured the pull on its support. In the same preparation we had attached a small magnetic probe to myosin. Electron paramagnetic resonance spectroscopy allowed us to distinguish contributions to the spectrum from populations of myosin heads in different states. We could follow the force and estimate those populations under the same conditions.

There was good reason to expect the spectrum to be informative. In our 1998 study of scallop muscle we had resolved two orientations of the light-chain domain of myosin separated by about $36^\circ$. On activation the fraction in the second orientation increased from about 50 to 67 percent. The two preferred angles remained essentially in place. Much of the change was in how many heads we found at each angle.

In the experiment we published in 1999, we started with the muscle already active. We increased the concentration of inorganic phosphate, a product of the hydrolysis of adenosine triphosphate (ATP). In scallop muscle we probed the light-chain domain. In rabbit psoas muscle we probed a different part of the molecule, the catalytic domain. In each case we used the spectral components to estimate the fraction in a strongly bound state in which myosin is attached to actin and retains adenosine diphosphate (ADP).

Here are the changes in that fraction between steady states, on a scale of zero to one. In scallop muscle the mean change was $+0.003$. In rabbit muscle it was also $+0.003$. The standard deviation in each case was $0.010$.

*Now uncover the force record.*

<!--page-->

## Two measurements on an active muscle

![Changes on adding inorganic phosphate. The force scale gives percent change from the original force. The molecular scale gives the change in the estimated strongly bound fraction in percentage points. Bars span one standard deviation on either side of the mean. Data from Baker and colleagues (1999), Table 1.](figures/force.png)

The force fell by 14 percent in the scallop preparation and by 40 percent in the rabbit preparation. In the second preparation, two fifths of the force had disappeared with very little change in the fraction we could resolve.

Consider the simplest account of force by occupancy. There are $N$ heads, a fraction $x$ occupy the assigned state, and each of those heads contributes the same mean force $f$. If all other contributions vanish, the predicted force is $F=Nxf$. Hold $N$ and $f$ fixed and a 40 percent fall in force requires a 40 percent fall in $x$ relative to its initial value. We saw no corresponding decline. For example, if half the heads had been in the assigned state, the predicted fraction would have fallen from 0.50 to 0.30. The starting value here is illustrative.

We can always divide the measured force by $Nx$, when it is positive, and assign a different mean force to the heads in each solution. If I cover the force record again, how will you determine the new value of $f$?

A molecular theory might predict a change in strain within a resolved state. Such a theory gives us a way to answer the question. So does a theory that relates the force to the chemical conditions of the ensemble. We changed the phosphate concentration. A theory that uses it has been given two different inputs. The experiment leaves room to distinguish those explanations.

<!--page-->

## What the chemical comparison predicts

I can now tell you how I would answer the question about the covered force record. I would ask to see the labels on the two solutions.

When myosin binds strongly to actin, inorganic phosphate can be released. Raising the activity of a product reduces the free energy available from that forward step. Where does the difference appear if the ratio of the two molecular populations stays fixed?

In the equation of state we proposed in 1999, the chemical potential of phosphate and the mechanical potential of the ensemble enter the same near-equilibrium balance. Compare two solutions at the same absolute temperature $T$. Keep the ratio of the activities of the two myosin states and the activity of available actin fixed. Subtract the two balances. With $a_1$ and $a_2$ the positive phosphate activities in the two solutions, the result per mole is

$$
\mu_{\mathrm{mech},2}-\mu_{\mathrm{mech},1}=-RT\ln\frac{a_2}{a_1}.
$$ {#eq-phosphate-balance}

Here $R$ is the gas constant. In the original treatment we approximated activities by concentrations relative to a standard concentration. The model takes the mechanical potential to be proportional to the measured isometric force for a given preparation, with a positive proportionality constant. If the second solution has the higher phosphate activity, the model predicts the lower force. To predict the size of the fall we also need the calibration between mechanical potential and force.

Holding the ratio exactly fixed is an idealization. The experiment estimated populations with finite precision. The near-equilibrium assumption concerns the reversible binding step in an active muscle that continues to consume ATP.

The important change in my thinking was to put the force of the muscle itself into the chemical balance. I could vary the chemistry and read the response mechanically. I then had to ask what made a population of different molecules one mechanical system.

<!--page-->

## Which attachments can replace one another?

Take a muscle small enough to draw on paper. Give it four distinguishable sites, each either occupied by an attachment or free. Admit all sixteen assignments. A $1$ denotes an attachment. Read the sites from left to right.

Suppose an attachment at the third site replaces the one at the second. Compare the two endpoints $1100$ and $1010$. Has the muscle returned to the same state?

![The six assignments with two attachments. The division between the pairs separates sites 1 and 2 from sites 3 and 4. Four assignments put one attachment in each pair. Only one preserves the particular sites occupied at the end of the exchange.](figures/sites.png)

If each site is distinguished, the final record admits just $1010$. If a separate support receives the pull of each pair and we count attachments per support, the reading changes from $(2,0)$ to $(1,1)$. Two choices in the first pair can accompany either of two in the second. Four assignments give the final reading. Count only the total and all six assignments give the same answer, two, before and after the exchange.

Now release whatever is attached at the first site. Starting from $1010$ leaves one attachment. Starting from $0110$ leaves two. Even the record $(1,1)$ fails to give the answer, although it suffices perfectly well if we release *both* sites of the first pair.

This is a way to find out what a measurement has preserved. Specify an operation. Apply it to two arrangements the measurement counts together. If the answers differ, we have identified a distinction we will need. Here it is the identity of the occupied site in the first pair. We can leave the second pair alone.

<!--page-->

## What returns when a muscle shortens?

Myosin can bind reversibly to actin. In the chemical thermodynamic account David Thomas and I developed, the binding transition is the molecular switch. The ensemble of switches acts on a common mechanical receiver. How far that receiver can move while the ensemble relaxes depends on the load. In this account the ensemble performs the power stroke as it relaxes against the load.

With the ends held fixed the muscle can develop force. It delivers no work of shortening to the supports. Allow it to shorten against a load and the load can gain energy. In both cases ATP turnover sustains the availability of the switches for further cycles.

Three familiar relations help keep the accounts separate. At fixed temperature and pH, taking water activity as unity and using the corresponding biochemical standard state, the free energy per mole of ATP hydrolysis is

$$
\Delta_r G=\Delta_r G^{\circ\prime}+RT\ln\frac{a_{\mathrm{ADP}}a_{\mathrm{P_i}}}{a_{\mathrm{ATP}}}.
$$ {#eq-atp}

The $a$’s are dimensionless activities, $R$ is the gas constant and $T$ is absolute temperature. Phosphate enters this expression even if the measured fraction of bound heads stays fixed.

For a reversible step that delivers available free energy $g$ entirely as mechanical work over a positive displacement $d$, the mean opposing force is

$$
F_{\mathrm{rev}}=\frac{g}{d}.
$$ {#eq-force-scale}

Identifying the step matters. In the binding comparison $g$ belongs to binding. Assigning the energy of an entire ATP cycle to that step would require a separate argument.

Finally consider a gas in a cylinder fitted with a piston. Over a quasistatic cycle its net work on the piston is

$$
W_{\mathrm{cycle}}=\oint p\,dV.
$$ {#eq-pv}

Here $p$ is the pressure and $V$ the volume. The gas returns to its initial state. The work can be positive because the pressures during expansion and compression can differ at the same volume. The weight raised by the engine records a change the final state of the gas cannot tell us.

What form can a working body preserve through all these changes? Boltzmann gave us a way to count it.

<!--sources-->

## Sources and further reading {.unnumbered}

J. E. Baker, I. Brust-Mascher, S. Ramachandran, L. E. W. LaConte and D. D. Thomas, [“A large and distinct rotation of the myosin light chain domain occurs upon muscle contraction”](https://doi.org/10.1073/pnas.95.6.2944), *PNAS* **95**, 2944–2949 (1998), Figures 5–6.

J. E. Baker, L. E. W. LaConte, I. Brust-Mascher and D. D. Thomas, [“Mechanochemical coupling in spin-labeled, active, isometric muscle”](https://doi.org/10.1016/S0006-3495(99)77100-6), *Biophysical Journal* **77**, 2657–2664 (1999), Table 1 and Eqs. 3–4. The two phosphate comparisons use different probes and concentrations. Each compares the preparation with its own control.

J. E. Baker and D. D. Thomas, [“A thermodynamic muscle model and a chemical basis for A.V. Hill’s muscle equation”](https://doi.org/10.1023/A:1005615925390), *Journal of Muscle Research and Cell Motility* **21**, 335–344 (2000).

[R²D Addendum 165](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md), §§165.1–8 and 165.14, traces the chemical thermodynamic model and its experimental history. [Addendum 213](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-213-the-form-of-muscle.md), §§213.1–5, treats form at several scales. The [Lean proof index for Addendum 213](https://github.com/r2dscience/r2d-lean/blob/b4c0b7cea0765cf9919b49a9d161602fab50e994/Addendum213/PROOFS.md) links the counting arguments to their formal statements. [Addendum 234](https://github.com/r2dscience/r2d-canon-publication/blob/a42bdef8d2788c4e0bb7e25486be841d745fc530/addenda/addendum-234-physical-realization-is-constrained-by-mathematical-compatibility.md), §§234.1–3, specifies the additional controls needed to test the sufficiency of a proposed state.
