# Correspondence, Dimension and Depth {#sec-correspondence-depth}

Two marks appear in a photograph. I move the camera to the right and take a second photograph. Again I see two marks. Which mark moved farther across the image?

A ruler applied to either photograph will tell me the distance between its two marks. Even if I know the camera displacement exactly, I have left out a comparison. Which mark in the second photograph belongs with the first mark in the first?

## One exchange at constant margins

Write down the two possible correspondences. Each row refers to one mark in the first image and each column to one in the second. A one records a match.

| First image | A, left | A, right | B, left | B, right |
|:---|---:|---:|---:|---:|
| Left | 1 | 0 | 0 | 1 |
| Right | 0 | 1 | 1 | 0 |
| Column totals | 1 | 1 | 1 | 1 |

![The row and column totals each stay at one. Only the correspondence has changed.](figures/partners.png)

In either table each row also totals one. To turn B into A add one to each diagonal entry and subtract one from each off-diagonal entry. This is the only kind of change possible if we preserve both margins. Once I specify the change in the upper left, its row and column fix two others. The last cell is fixed by either remaining total.

At this point we could equally well be deciding which of two tidal contributions carries an additional radial mark or which of two observations belongs to a particular crossing of a street. The same calculation will recur in Chapters 44 and 50.

## Why three contrasts?

Ask any finite collection of binary questions about each entry. Keep every distinct joint answer the enclosure admits. Let $d$ be the number of joint answers and $p$ the number of independent questions after removing constant and linearly redundant readings. Independence here means linear independence of the columns of answers together with the constant column.

There are $d-1$ independent variations of the cell counts at fixed total, counting dimensions over the reals. Recording the separate margins resolves $p$ of them. If there remains at least one variation of correspondence, then $d\ge p+2$. On the other hand the $p$ chosen questions separate all the joint answers. Two answers agreeing on those questions would also agree on every dependent one. Hence

$$
p+2\le d\le 2^p.
$$ {#eq-correspondence-minimum}

Neither zero nor one independent question will do. With two the bounds coincide at four. We have recovered the complete two-by-two table. A catalogue missing even one cell cannot support the exchange we just made.

For counts $(u,v,w,z)$ in row order, use the three contrasts

$$
X=u+v-w-z,\quad Y=u-v+w-z,\quad Z=u-v-w+z.
$$ {#eq-correspondence-contrasts}

The first two compare the margins. The last compares agreement with disagreement. With total $T$ we can recover $4u=T+X+Y+Z$, and similarly for the others by reversing the appropriate signs. The two records above have $T=2$, $X=Y=0$ and $Z=2$ or $-2$. Holding the margins fixed left one freedom. Allowing them to change as well gives three.

This is the dimension of the smallest complete variation that permits a change of partners invisible to the separate reports. Physical depth calls for a further test.

## Moving the camera

Use two calibrated parallel pinhole cameras of common focal length $f$ with horizontal separation $B$. Measure horizontal coordinates relative to the principal point of each image. Put two stationary points on one image line, visible from both cameras. A point at lateral coordinate $x$ and depth $D>0$ projects to $L=fx/D$ and $R=f(x-B)/D$. Its disparity $d=L-R$ and its image at a fraction $t$ along the baseline are

$$
d=\frac{fB}{D},\qquad u(t)=(1-t)L+tR.
$$ {#eq-correspondence-depth}

Take $fB=12$ in consistent units. The two image lists are $4,6$ and $0,2$.

| Partners of 4 and 6 | Disparities | Depths | Image a quarter of the way across |
|:---|:---|:---|:---|
| 0 and 2 | 4 and 4 | 3 and 3 | 3 and 5 |
| 2 and 0 | 2 and 6 | 6 and 2 | 3.5 and 4.5 |

A third image settles the question even if I cannot follow a single mark through the movement of the camera. Measure $M_2(t)$, the sum of the squared positions in each image. Squaring the interpolation formula and summing gives

$$
\sum_i d_i^2=\frac{(1-t)M_2(0)+tM_2(1)-M_2(t)}{t(1-t)},\qquad 0<t<1.
$$ {#eq-disparity-moment}

The two answers are 32 and 40. Both scenes have the same sum of disparities. They disagree on its division between the two points.

For larger scenes the same three images can leave different assignments unresolved. The guarantee here comes from the four cells. Within that comparison we have specified both a missing distinction and an instrument for recovering it.

Does this make the third contrast depth? The contrast preserves a correspondence. The optical comparison identifies that correspondence with a set of physical depths under a specified change of reference. If I keep the two images and discard the camera calibration, I can still compare disparities after matching. I have given up the lengths.

What would play the corresponding role for a return? Two clock faces can give me the same pair of readings before and after a passage. Which record would establish how long the passage took?

## Sources and further reading {.unnumbered}

[Addendum 220](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-220-why-three.md), §§220.3–5, and [Addendum 221](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-221-why-three-dimensions.md), Theorem 221.1, derive the minimum comparison. [Addendum 222](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-222-what-is-depth.md), §§222.5–7, gives the calibrated example, reconstruction criterion and limits of finitely many views.
