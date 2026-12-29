# Interference and Entanglement {#sec-interference-entanglement}

Two openings illuminate a screen. I can close each opening in turn and measure the intensity at a particular position. When I open both, there can be a dark fringe at that position. Which measurement of the separate contributions would have allowed me to predict the darkness?

## Two ways to lose a comparison

Suppose we have two sets of separate reports $A,B$. Each distinct complete answer in $X$ supplies a pair of reports. Let $w_s$ count the complete answers giving pair $s$. Some pairs may never occur. Other pairs may have several answers. Write $D$ for the number of missing pairs and $E$ for the sum of $w_s-1$ over occupied pairs. Counting one place per occupied pair and adding the extra answers gives

$$
|X|+D=|A|\,|B|+E.
$$ {#eq-recombination-deficit}

For example, let the four answers report $00,00,11,11$. There are four complete answers and $2\times2$ possible pairs on paper. Two missing pairs have exactly compensated for two extra answers. For a separate count followed by unrestricted recombination to reproduce the complete alternatives once apiece we need both $D=0$ and $E=0$.

Suppose instead that I only wish to recover the response at one point on the screen. Different complete answers can share a pair of reports if they agree on that response. The physical test for replacing one contribution by another is to keep the permitted partner comparisons available and ask which of the responses change. A contribution that gives the right answer when its partner is absent may fail this test.

Take two signed contributions of magnitudes two and one. If I first square each and then give you both squares, the answer is always four and one. Square their sum instead and the result can be nine or one. The two separate reports have preserved all the information needed to calculate the sum of the squares. They have surrendered the agreement of the signs. The screen gives us a continuous version of this comparison.

## The missing measurement at a fringe

In a coherent representation of the joint preparation, the two contributions at the selected point are $z_j=a_je^{i\phi_j}$, with nonnegative magnitudes. Assume that changing the relative phase preserves those magnitudes and that the receiver reads intensity proportional to

$$
|z_1+z_2|^2=a_1^2+a_2^2+2a_1a_2\cos(\phi_1-\phi_2).
$$ {#eq-interference-cross}

The last term is twice the real part of $z_1^*z_2$. Give each contribution unit magnitude.

| Phase difference | First intensity alone | Second intensity alone | Together |
|---:|---:|---:|---:|
| $0$ | 1 | 1 | 4 |
| $\pi/2$ | 1 | 1 | 2 |
| $\pi$ | 1 | 1 | 0 |

These figures assume we can preserve the remaining contribution when blocking the other. A shutter that changes the field at both openings would require its own calibration. Even with perfect shutters, the separate intensities leave us needing a phase reference. A common change in phase cancels in the product. Changing the phase of just one contribution need not cancel.

Associate a normalized marker state $m_j$ with each contribution. The marker could be a polarization that distinguishes the two alternatives. The summed intensity now contains $2\operatorname{Re}(z_1^*z_2\langle m_1|m_2\rangle)$. Orthogonal markers remove this contribution when all marker results are pooled. Sorting the same records into the sum and difference marker channels can reveal opposite fringes. Their sum is unchanged. What we retain about the pairing decides which comparison we can make.

## Two receivers

The following two preparations agree on every separate spin measurement. One is the singlet

$$
|\Psi^-\rangle=\frac{|0\rangle_A|1\rangle_B-|1\rangle_A|0\rangle_B}{\sqrt2}.
$$

The other is an equal statistical mixture of the two displayed product states. Tracing over either side gives the same local state $I/2$ in both preparations. Even a joint measurement in the displayed basis gives the same distribution. The partners always disagree.

Use the sum and difference states of Chapter 34 at both detectors. In the singlet the equal-output amplitudes cancel. In the mixture each product state gives all four pairs with equal weight. The probability of unlike results is now one for the singlet and one half for the mixture.

R²D gives the joint preparation priority in specifying which detector alternatives belong together. To call this entanglement we need the additional cross-setting evidence. Two ordinary switches connected to remain opposite would pass the first comparison.

## Which independence fails?

Let $a,a'$ denote two settings here and $b,b'$ two there. Write $E(a,b)$ for the mean product of two outputs valued $\pm1$. Consider a model in which a complete variable $\lambda$ has the same distribution for every chosen setting pair, and the conditional joint law factors as

$$
p(A,B\mid a,b,\lambda)=p(A\mid a,\lambda)p(B\mid b,\lambda).
$$ {#eq-bell-factorization}

At fixed $\lambda$ the four local means $u,u',v,v'$ lie in $[-1,1]$. Then $|u(v+v')+u'(v-v')|$ is at most $|v+v'|+|v-v'|=2\max(|v|,|v'|)\le2$. The same bound survives averaging over the common distribution. This gives the CHSH bound on $|E(a,b)+E(a,b')+E(a',b)-E(a',b')|$.

The calibrated singlet rule $E(a,b)=-\cos(a-b)$ for coplanar axes gives $2\sqrt2$ at angles $0,\pi/2,\pi/4,-\pi/4$ in the indicated order. A setting-independent ensemble of those conditional products cannot supply that answer. For the singlet each detector still assigns probability one half to either outcome, whatever the distant setting. We can change the comparison without supplying either experimenter a controllable signal in the local record.

The quantitative obligation for an R²D account is clear. To predict that value we would have to derive the joint weights across the four settings or supply their physical representation, as we did here. Knowing that the joint domain comes first tells us which relationship to seek. Many different joint domains have the same margins.

## Sources and further reading {.unnumbered}

[Addendum 204](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-204-when-can-the-ones-be-replaced-separately.md), §§204.2–5, establishes the two failures of recombination and the stronger test using both orders of continuation. [Addendum 214](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-214-what-must-occur-together.md), §§214.8–10, examines what aggregate counts retain of a correspondence. J. F. Clauser, M. A. Horne, A. Shimony and R. A. Holt, [“Proposed Experiment to Test Local Hidden-Variable Theories”](https://doi.org/10.1103/PhysRevLett.23.880), *Physical Review Letters* **23**, 880–884 (1969).
