# What Computation Preserves {#sec-mathematics-of-compatibility}

I am going to give a computer the four attachment sites of Chapter 1. Two are occupied and two are empty. Before I tell the computer which attachments to release, it must put away the original record and keep only a summary. How much must it remember?

In one version of this experiment I may release everything attached to either the first pair or the second pair. I ask how many attachments remain. In a second version I reserve the right to release whatever is at any *one* site as well. The six possible starting records are exactly the same. The memory the computer needs has changed.

## Before the question is known

The first two columns of answers are the totals left after releasing a pair. The last four give the totals after releasing a single site.

| Start | First pair | Second pair | Site 1 | Site 2 | Site 3 | Site 4 |
|:---:|---:|---:|---:|---:|---:|---:|
| $1100$ | 0 | 2 | 1 | 1 | 2 | 2 |
| $1010$ | 1 | 1 | 1 | 2 | 1 | 2 |
| $1001$ | 1 | 1 | 1 | 2 | 2 | 1 |
| $0110$ | 1 | 1 | 2 | 1 | 1 | 2 |
| $0101$ | 1 | 1 | 2 | 1 | 2 | 1 |
| $0011$ | 2 | 0 | 2 | 2 | 1 | 1 |

For the first task three labels suffice. Retain the number in the first pair. The number in the second is two minus that number. No two of the three labels can be merged, since releasing the second pair gives three different answers.

Add just the question about site 1. The four middle rows split into two groups and we need four labels. Add the question about site 3 as well. Each of the two groups splits again. Six labels are now necessary. Questions about sites 2 and 4 cost us no further distinctions.

If I give the computer the question *before* it prepares the summary, a particular single-site release requires only two possible answers. The time at which I disclose the question belongs to the computational problem.

## A minimum and its units

For a nonempty finite domain let $K$ be the number of distinct rows of answers to all the permitted questions. Chapter 7 showed that different rows must have different labels and that the row itself suffices. With fixed-length binary storage the least number of bits is therefore

$$
b_{\min}=\min\{b\in\mathbb N:2^b\ge K\}=\lceil\log_2 K\rceil.
$$ {#eq-computation-bits}

Three labels and four labels both fit in two bits. The fifth distinction requires a third bit. The physical memory can have the same size through a change in the mathematical requirement, just as a detector can have the same number of channels through a change of calibration.

This bound allows arbitrary encoding and decoding. It leaves open the cost of finding the right label, computing an answer, and maintaining the memory. A table containing every row can attain the bound on the length of the stored label while requiring a very large apparatus to read it.

For example, a device can count the assignments with two attachments by listing all sixteen binary arrangements. It can also compute the coefficient of $z^2$ in $(1+z)^4$. The product works because the four sites can be assigned separately before the total is selected. A load that requires continuous support during an exchange introduces the further condition of Chapter 4. Expanding the polynomial more efficiently leaves that condition entirely unexamined.

## One question with several possible endings

How large can the minimum be if the final answer is always yes or no? Put a bank of counters on the same shaft. Counter $j$ records the number of steps modulo $j$. Suppose you already know the readings of counters 1 through 7. The least common multiple of their periods is 420. Two step counts agreeing on all seven therefore differ by a multiple of 420.

Add counter 8. Since 420 leaves remainder 4 on division by 8, exactly two positions of the new counter are compatible with the old readings. Add counter 9 after that. The common period is now 840, whose multiples reach three residues modulo 9. Counter 10 adds no further distinction once the others are in place.

In general let $R_n$ be the least common multiple of $1,\ldots,n$. The number of extensions to counter $n$ of an attainable earlier record is

$$
h(n)=\frac{n}{\gcd(n,R_{n-1})}=\frac{R_n}{R_{n-1}}\qquad(n\ge2).
$$ {#eq-computation-recurrence}

If $n=p^k$ is a prime power, only the last factor $p$ is missing from the earlier period. If two distinct primes divide $n$, the earlier divisors obtained by dividing by each of those primes have least common multiple $n$. The answer is then one.

Ask just whether the new counter will read zero after a further number of steps that I have yet to specify. Any two possible positions can be distinguished by choosing the ending that brings the first to zero. Every one of the $h(n)$ positions must therefore remain distinguishable. The output needs one bit. At a new prime period the retained record must allow for every position of that period.

In R²D the information we attribute to the computer describes the distinctions that survive replacement for a particular use. The apparatus itself must realize and sustain those distinctions. Adding a question to the specification can change the required count even while the entire physical history under examination stays fixed.

There is a way for a controller to get by with less. We may only need it to choose a response that works, even when it cannot tell us what would happen under every other choice.

## Sources and further reading {.unnumbered}

[Addendum 178](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-178-information-and-recursive-replacement.md) and [Addendum 180](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-180-computation-and-recursive-replacement.md) distinguish information and computation from the physical organization they describe. [Addendum 186](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md), §186.2, gives the continuation comparison. [Addendum 235](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-235-prime-recurrence-and-the-elementary-multiplicity-of-replacement.md), §§235.3–5, develops the prime recurrence and its stronger iterated tests.
