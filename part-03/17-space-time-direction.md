# Space, Time and Direction {#sec-space-time}

When I reverse the direction in which I measure a displacement, the number of completed clock beats need not change. When I exchange the beginning and end of the entire passage, the signed clock difference changes too. Can we express both reversals in a count before we introduce a meter or a second?

## Let the total change

In Chapter 15 I held the total of a four-cell record fixed. Now compare two records of the same four answers and subtract the entries of the first from those of the second. Write the four signed changes as $(u,v,w,z)$. Along with the three contrasts $X,Y,Z$ we have a fourth reading, the common change $T=u+v+w+z$.

What singles out this reading? Suppose I want an additive scalar unchanged by any permutation of the four labels. An increment of one in any one cell must give the same value, say $a$. By addition and subtraction the scalar on every integer change is $aT$. Its scale is free. Its form is fixed.

Apply the agreement comparison of Chapter 14 to two changes $d=b-a$ and $e=h-g$. We count agreements between the two ends and between the two beginnings, then subtract the agreements obtained by crossing beginnings with ends. The result is $A(d,e)=\sum_i d_i e_i$. In terms of the reports $p=(T,\mathbf X)$ and $q=(S,\mathbf Y)$, expanding the four products gives

$$
B(p,q)=4A(d,e)=TS+\mathbf X\cdot\mathbf Y.
$$ {#eq-report-agreement}

Every cell has been given the same weight. A reference that adds one in every cell has all three contrasts zero. Against that reference only the common change registers.

## Which reports can serve as references for one another?

Give a report its contrast-reversed partner $p^*=(T,-\mathbf X)$. Work in a catalogue admitting those partners. If our counts are integral, we may have to regroup them before admitting a reversal. For example a single count in the first cell has report $(1,1,1,1)$. Its partner would require half-integer changes. Doubling the counts allows the partner $(-1,1,1,1)$ in cell coordinates.

Select the side $T\ge0$. Require every selected report to retain its partner and every two selected reports to have nonnegative agreement. The latter condition says that one can use either to check the order assigned by the other without obtaining the opposite sign. Comparing each with its own partner now requires

$$
Q(p)=B(p,p^*)=T^2-X^2-Y^2-Z^2\ge0.
$$ {#eq-report-interval}

This condition also suffices for the largest such family. If two reports obey it, $TS\ge\|\mathbf X\|\,\|\mathbf Y\|$, so even the most negative possible dot product cannot make their agreement negative. Their partners satisfy the same bound.

The one common term and three opposed terms follow from the complete four-cell comparison under these permissions. We have specified the comparison that can distinguish a common advance from changes of correspondence. To read a clock and three spatial directions physically we still have to identify the passage, the repeated standard and a way of comparing the contrasts with measured displacements.

## Reading an order

Take a report $(T,X,Y,Z)=(8,4,0,0)$. Any reference with $S>0$ and $\|\mathbf Y\|<S$ gives it a strictly positive reading. In contrast, $(0,4,0,0)$ gives readings of opposite sign against the two references $(8,\pm4,0,0)$. This is the basis for calling the latter separation spatial. There is no order on its two ends common to those references. Both tests can be made with whole counts.

A linear physical reading of an oriented structural distinction $\ell$ takes the form

$$
x=L_\Phi\ell.
$$ {#eq-spatial-calibration}

The background must supply a stable interval $L_\Phi$ and specify which direction it measures. Identifying the common reading with a clock requires the separate tests of Chapter 16. Forming $Q$ by itself measures neither distance nor duration.

## Which end is later?

Exchanging the two complete records replaces $p$ by $-p$. If we do the same to every reference, $B(-p,-q)=B(p,q)$. All the agreements survive. So does $Q$. We could have selected the other side throughout.

A measured change of background can decide this remaining question. Name the ends A and B without assigning an order. Suppose the complete opposed leg counts are 100 and 50, with background counts six at A and twelve at B in one common unit. Suppose Postulate 5 accounts for the entire change of that background over the closure. The required after-to-before ratio is two. A followed by B works. B followed by A gives one half. If the leg counts were equal and the background unchanged, either order would pass this test.

The arrow here comes from the directional assignment of the Second Law together with an independently identified receiver. The geometry of the reports preserved both choices. Keeping those operations separate is essential when we describe motion relative to another observer.

## Sources and further reading {.unnumbered}

[Addendum 226](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-226-what-makes-a-correspondence-spatial-or-temporal.md), §§226.1–4, proves the common scalar and order criteria. [Addendum 227](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-227-which-end-of-a-passage-is-later.md), §§227.1–4, treats simultaneous reversal and the test at named ends. [Addendum 228](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-228-what-must-a-return-renew.md) examines which further renewal requirements select a direction.
