# Energy, Force and Mass {#sec-energy-force-mass}

I know the force exerted by a muscle. I also know the distance through which a single myosin switch can move an unloaded probe. Can I multiply the two measurements to find the work of one switch?

The product has the right dimensions. To interpret it, picture a thousand heads acting on the same filament. Even if I know exactly how far one head can move in isolation, how far does the common receiver move while that head changes state? And what does my force transducer measure if the receiver is held fixed?

## Giving energy units to a count

Take two classes $i,k$ in a common thermodynamic comparison. Let $\Theta_i,\Theta_k$ be their positive complete counts before applying a separate output load. We have already obtained the dimensionless change $\Delta S+\Delta P=\ln(\Theta_k/\Theta_i)$. At specified temperature and pressure suppose the equilibrium comparison admits the Gibbs calibration per event,

$$
\ln\frac{\Theta_k}{\Theta_i}=-\frac{\Delta G_{\mathrm{th}}}{k_BT}.
$$ {#eq-gibbs-mapping}

Here $\Delta G_{\mathrm{th}}$ is final minus initial Gibbs free energy. The subscript distinguishes it from a logarithm of structural occupancy. For an amount of substance measured in moles the corresponding energy unit per mole is $RT$.

Suppose productive retention has the work calibration $\Delta W_{\mathrm{ret}}=k_BT\Delta R$, positive for work retained against the forward change. Using the proportional occurrence and occupancy relations of Chapter 9 within their range of applicability gives

$$
\frac{c_k}{c_i}\simeq\exp\left[-\frac{\Delta G_{\mathrm{th}}+\Delta W_{\mathrm{ret}}}{k_BT}\right].
$$ {#eq-retained-occupancy-physical}

Consider the last row of the table in Chapter 13. A complete ratio of $9/4$ gives a favorable energy of $k_BT\ln(9/4)$. An opposing work of this magnitude brings the predicted occupancy ratio to one. A measurement of equal populations would then conceal both the chemical advantage and the load that retains it. If we had included the load in the original complete counts, applying it again here would count it twice.

## One displacement under a common load

Let $g$ denote the available free energy of a specified forward step, including its multiplicity contribution. Let $d_{\mathrm{eff}}$ be the positive displacement conjugate to the measured constant force for that step. At reversible balance,

$$
F_{\mathrm{stall}}=\frac{g}{d_{\mathrm{eff}}}.
$$ {#eq-enclosing-force}

Stall fixes the balance between the two possible directions. A displacement in the work comparison can be a *virtual* step. During an interval in which the muscle ends remain fixed the actual work of shortening at those ends is zero.

Here is a specific assignment that can be checked. In the ideal binary ensemble of $N$ switches, let a complete set of $N$ equivalent steps correspond to displacement $d$ of the common receiver. Give one step a share $d/N$. For $k$ attachments followed by $k+1$, the binomial ratio is $(N-k)/(k+1)$. If the favorable chemical contribution at fixed activities is $B^\circ$ per step, the proposed isometric force satisfies

$$
\frac{F_{\mathrm{iso}}(k)d}{N}=B^\circ+k_BT\ln\frac{N-k}{k+1}.
$$ {#eq-switch-force}

For four sites with one attachment, the entropic term is $k_BT\ln(3/2)$. On the next step it changes sign. Suppose $d$ were eight nanometers in this illustration. The interval compared with the ensemble force per step would be two nanometers. Changing the number of participating sites would require a new comparison. Chapter 23 considers how to test the interval assignment independently of the fitted force.

## Where does a clock enter?

Energy per event and energy per second require different evidence. A reversible balance can be identified without measuring a rate. To predict a power we also need the number of productive passages per unit time. Counting every return of every switch would include closures during which the receiver did no external work.

For a radiative mode the calibration $hf$ uses a frequency measured against a clock and Planck's constant $h$. For a composite system the measured energy and momentum refer to a common observer. Relativistic mechanics gives the invariant combination

$$
E^2-c^2|\mathbf p|^2=m^2c^4.
$$ {#eq-energy-momentum}

Here $c$ denotes the vacuum propagation speed. For positive energy in a rest frame the response is $mc^2$. A change of observer can alter both $E$ and $\mathbf p$ while preserving that response. Chapter 41 will build the invariant from paired readings and specify where the physical calibration enters.

What survives in each case depends on the comparison. A thermal measurement may reveal both the switching distinction and the clock against which it recurs. What happens when only one of these is available?

## Sources and further reading {.unnumbered}

[Addendum 160](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-160-recursive-scaling-before-fundamental-constants.md), §§160.2–4, separates recurrence scaling from closure. [Addendum 165](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-165-muscle-contraction-the-experimental-origin-of-r2d.md), §§165.3–7, and [Addendum 213](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-213-the-form-of-muscle.md), §213.7, give the binding comparison and its mechanical normalization. [Addendum 163](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-163-the-ruler-and-the-clock-across-the-horizons.md) treats the propagation calibration. The four-switch displacement is illustrative.
