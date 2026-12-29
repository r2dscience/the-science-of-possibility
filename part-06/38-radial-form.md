# The Radial Form of an Orbital {#sec-radial-form}

The $2s$ and $2p$ states of the ideal hydrogen atom belong to the same energy level. At twice the ground-state length $a$, the $2s$ radial amplitude vanishes. The $2p$ amplitude at that distance is appreciable. In what sense do these states have the same size?

Write $x=r/a$. The two radial amplitudes, apart from constants of normalization, are $(1-x/2)e^{-x/2}$ and $xe^{-x/2}$. With the angular factor normalized, the probability in an interval $dr$ is proportional to $r^2|R(r)|^2\,dr$. Consider the length

$$
\mathcal L[R]=\frac{\int_0^\infty r^2|R|^2\,dr}{\int_0^\infty r|R|^2\,dr}
=\frac{1}{\langle 1/r\rangle}.
$$ {#eq-radial-length}

Use $\int_0^\infty x^m e^{-x}dx=m!$ for nonnegative integers $m$. The constants multiplying the amplitudes cancel.

| State | Numerator in $x$ | Denominator in $x$ | $\mathcal L$ |
|:---|---:|---:|---:|
| $2s$ | $2!-3!+4!/4=2$ | $1!-2!+3!/4=1/2$ | $4a$ |
| $2p$ | $4!=24$ | $3!=6$ | $4a$ |

![Ideal hydrogen densities per unit of the scaled radius. The two marks at radius two show the node of the 2s density and the nonzero 2p density.](figures/radial.png)

Neither the position of a maximum nor the mere existence of a node gave us the common length. We had to specify exactly how to average. I want a count that will explain both this agreement and the freedom to change radial form.

## What may change independently?

Divide $s$ marks between two contributions $b,c$ with $b+c=s$. There are $j=s+1$ divisions. Permit one mark to be added or removed. Require the weight for changing either contribution to depend only on its own count. Require also that the total weight for adding depend only on $s$, and likewise for removing.

Compare $(b+1,c)$ with $(b,c+1)$. The increment in the first addition weight from $b$ to $b+1$ must equal the increment in the second from $c$ to $c+1$ for every $b,c$. Both increments are therefore the same constant $B$. The addition weights are $A_i+Bt$ for a contribution of size $t$. The removal weights are $\beta t$, since removal at zero is impossible.

At two marks the signed comparison of Chapter 37 reads $1,-2,1$ on the three divisions in order. At one mark no pair is available. Require the weighted extensions from either one-mark division to give zero against that contrast. The two equations are $A_2+B=2A_1$ and $A_1+B=2A_2$. Hence $A_1=A_2=B=\alpha$. We have obtained a common rule,

$$
u_i(t)=\alpha(t+1),\qquad d_i(t)=\beta t,\qquad \alpha,\beta>0.
$$ {#eq-radial-weights}

The extra cancellation mattered. The rule $u_i(t)=2+t$ also preserves the total for each $s$, but leaves a contrast of $-1$ in each one-mark test.

## A square and an inverse count

Before weighting, each division has $j+1$ ways to add a mark and $j-1$ ways to remove one, counted with the indicated multiplicities. The $j$ divisions supply $2j^2$ incidences. The excess of additions over removals divided by their sum is $1/j$.

Measure change by summing the weighted differences between neighboring values and the present value, then dividing by the $2j$ available incidences. This denominator specifies the comparison. Between adjacent levels the same link multiplicity occurs in both directions. With $z=\alpha/\beta$, a stationary weight per division is $2jz^{j-1}$, since multiplying it by the forward factor $\alpha/(2j)$ gives the reverse weight from level $j+1$. The total over all divisions is finite precisely for $z<1$ on the unbounded sequence. Balance across each cut forces this same ratio.

Express the response in the original incidence measure by multiplying its values by $z^{(j-1)/2}$. In the transformed operator the two directional coefficients then agree at $\sqrt{\alpha\beta}$. The diagonal coefficient was $-(\alpha+\beta)/2+(\beta-\alpha)/(2j)$. Removing the constant and dividing by the common coefficient leaves the unbiased neighboring average plus $g/j$, where $g=(\beta-\alpha)/(2\sqrt{\alpha\beta})$. The inverse term has appeared before a radius has been assigned.

## Which radial responses fit?

At angular order $\ell$, put $t=j-\ell-1$ and $d=2\ell+2$. Separating the angular contrast from the common comparison gives the radial recurrence of Addendum 237,

$$
(t+d)F_{t+1}+tF_{t-1}=[2\Lambda(t+d/2)-2g]F_t .
$$ {#eq-radial-recurrence}

Here $F_t$ is the radial factor at level $j=t+\ell+1$, and $\Lambda$ is its eigenvalue under the neighboring average plus the inverse term. The lower term drops out at zero. On the bound branch $\Lambda=\cosh\eta>1$, the weighted generating series with coefficients $\binom{t+d-1}{t}F_t$ sums near zero to

$$
F_0(1-e^\eta v)^k(1-e^{-\eta}v)^{-k-d},\qquad
k=g/\sinh\eta-d/2.
$$

Finite incidence norm requires analyticity inside the unit disk. Unless $k$ is a nonnegative integer the first factor has a singularity at $v=e^{-\eta}$, inside that disk. Conversely nonnegative integer powers there give exponential decay of the coefficients. Write $n=k+\ell+1$. Then $n\sinh\eta=g$. At fixed $n$ the spatial labels and their number are

$$
\Gamma_n=\{(\ell,m):0\le\ell<n,\ -\ell\le m\le\ell\},
$$ {#eq-atomic-admission}

$$
W(n)=\sum_{\ell=0}^{n-1}(2\ell+1)=n^2.
$$ {#eq-atomic-n-square}

The level $j$ varies within one radial expression. The shell label $n$ is common to the entire family above.

## Calibrating the ruler

Give each level length $\delta$, write $r=\delta j$ and set $g=\delta/a$. This specifies how the bias changes with resolution. As $\delta$ tends to zero at fixed positive $r$, $t\eta$ approaches $r/(na)$. The finite polynomial remaining after removal of $e^{-\eta t}$ has terms proportional to $\binom ti(1-e^{2\eta})^i$. Each tends to $(-X)^i/i!$, where $X=2r/(na)$. The resulting associated Laguerre form is

$$
R_{n\ell}(r)\ \propto\ X^\ell e^{-X/2}L_k^{2\ell+1}(X).
$$ {#eq-radial-limit}

Orthogonality against every lower degree in the positive weight $X^{2\ell+1}e^{-X}$ gives $k$ positive nodes. Fewer sign changes would let us multiply by a lower-degree polynomial canceling every change of sign, giving a nonzero integral. The mean of $X$ in that weight times the squared polynomial is $2k+2\ell+2=2n$, the diagonal coefficient in the Laguerre recurrence. Consequently $\mathcal L=(na/2)2n=an^2$ throughout the shell.

For reduced mass $\mu$, reduced Planck constant $\hbar=h/(2\pi)$ and Coulomb potential $-\kappa/r$, the physical calibration is $a=\hbar^2/(\mu\kappa)$ and the nonrelativistic bound energy is

$$
E_n=-\frac{\mu\kappa^2}{2\hbar^2n^2}=-\frac{E_*}{n^2}.
$$ {#eq-atomic-energy}

## Move the node and keep the ground state

Multiply the weights in both directions on link $j$ to $j+1$ by $h_j=j+\beta/(\alpha+\beta)$. Each balance survives. The change of one contribution can now depend on its partner. In this modified comparison the first-degree response has its zero at $\bar j=(\alpha^2+4\alpha\beta+\beta^2)/(\beta^2-\alpha^2)$. The same scaling gives $\delta\bar j\to3a/2$. The limiting one-node amplitude is proportional to $(1-2r/(3a))e^{-r/a}$. The ground profile has stayed fixed while the positive node has moved from $2a$ to $3a/2$.

The node tests a relationship that the ground state leaves undecided. We have specified how two contributions may be replaced within one spatial expression. In an atom with two electrons we face a further question. Which expressions can be occupied together?

## Sources and further reading {.unnumbered}

[Addendum 237](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-237-the-radial-form-of-an-atomic-orbital.md), §§237.2–10, derives the angular separation, generating series, polynomial limit, common length and modified link comparison. See also the NIST Digital Library of Mathematical Functions on [hydrogenic radial functions](https://dlmf.nist.gov/18.39#E37) and the [Meixner to Laguerre limit](https://dlmf.nist.gov/18.21#E8).
