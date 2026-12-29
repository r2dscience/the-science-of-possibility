# A Boundary Defines a Count {#sec-boundary-count}

I photograph a muscle before and after an exchange of attachments. Two cameras take the second picture. Both show sites 1 and 3 occupied. How many times did the muscle arrive at that arrangement?

The shutter counts will be of little help. I can make a hundred copies of the second picture. I can also wait for the muscle to leave that arrangement and return, and obtain a photograph indistinguishable from the first hundred.

Something about the identity of a return has to be supplied before any of these pictures can enter a count of returns. In Part I we were able to set that difficulty aside for a while. We wrote down six arrangements of two attachments and dealt with each once. We have now come to the word *once*.

## The unit of a count

A count boundary $B_n$ specifies a comparison. It determines which joint realizations of the immediately subordinate peers are admissible, which of them are distinct and which count together as a readable state. A peer here is one of the subordinate contributions compared at the same level. The index $n$ locates the comparison in a hierarchy. It has no units of length or time.

The readable state is a *macrostate* relative to $B_n$. One compatible joint realization is a *microstate*. Two microstates can be distinct in the count even when the boundary reads only their common class. These are roles. To ask which of two sites bears an attachment I have to distinguish the sites. To ask which of two muscles bears a load I may have to distinguish whole muscles in exactly the role the sites played in the first comparison.

Write $\mathfrak M_n$ for the set of native microstates and $\mathcal M_n$ for the readable classes. The classification is

$$
\pi_n:\mathfrak M_n\longrightarrow\mathcal M_n.
$$ {#eq-native-class}

For a finite domain the native multiplicity and its logarithmic coordinate are

$$
W_{n,i}=|\pi_n^{-1}(i)|,\qquad S_{n,i}=\ln W_{n,i}.
$$ {#eq-native-count}

The vertical bars count distinct members. The inverse image, sometimes called the fiber of $i$, consists of precisely those realizations classified as $i$. If we include a proposed label with no realization, its count is zero. Its logarithm is undefined. An empty place that *can* be occupied is quite a different matter.

## From a description to a member

Suppose the two attached sites can be entered on a form in either order. A technician can write $13$ or $31$ for the photograph I described. A second form has the four boxes of Chapter 1. On it the technician writes $1010$.

| Presentation | Native arrangement | Number attached |
|:---|:---:|---:|
| List $13$ | $1010$ | 2 |
| List $31$ | $1010$ | 2 |
| Boxes $1010$ | $1010$ | 2 |
| List $24$ | $0101$ | 2 |

The four lines illustrate three counts. There are four records, two distinct arrangements in the records and one total. The complete class with that total still admits six arrangements.

Let $D_B$ contain all the presentations admitted for a comparison. A map $\rho_B$ identifies presentations that give the same native realization. It is a *surjection*, meaning that every native realization has at least one presentation. A second map classifies those realizations.

$$
D_B\xrightarrow{\rho_B}\mathfrak M_B\xrightarrow{\pi_B}\mathcal M_B.
$$ {#eq-identification}

To count class $i$ from this collection take the set of distinct images,

$$
W_B(i)=\left|\{\rho_B(d)\mid d\in D_B,\ \pi_B(\rho_B(d))=i\}\right|.
$$ {#eq-compat-native}

The assumption that every member is represented matters. Four lines from an experiment establish at most the part of the class they cover. Even a list containing an entry for every member can distort the count if we retain duplicate descriptions. Suppose there is one form for each of the six arrangements and two additional forms for $1010$. Equal sampling of the eight forms gives that arrangement three eighths of the weight. Equal sampling of the arrangements gives it one sixth.

Now imagine the two digits on the form report *which attachment came first*. A load might be supported in one order and lost in the other. The entries $13$ and $31$ can then be different native histories. Erasing order on the grounds that it was irrelevant to the previous experiment would destroy the very comparison we set out to make.

## What the boundary contributes

I can calculate the number six by choosing two of four sites. To do so I have already used a great deal of structure. I have four distinguishable places. Each may contribute once. All six pairs are possible. Their order of inscription is immaterial. The physical assertion that all the pairs can support a given load would require a further comparison with the load.

This is the sense in which R²D puts the *One* before the *ones*. The enclosing multiplicity specifies what a member is and which other members can replace it. We may enumerate those members in any order. We must know the criterion for membership even to make the first entry.

The distinction persists when a boundary changes. A class can become a single alternative of the next comparison. The new comparison can preserve a distinction absent from an old record, or cease to distinguish a difference that once mattered. Which of these happens is a question about the two enclosures. No amount of copying or deleting records in my laboratory settles it.

Take the two pictures with which I began. If they are two views of one passage, the passage has occurred once. If they show two passages, they can record two occurrences of exactly the same alternative. We have learned how to count that alternative among the possibilities. What has to return for us to give it a second tally?

## Sources and further reading {.unnumbered}

[Canon, Part I](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-i.md), §§3.1–3.2 and Appendix C, defines the native count. [Addendum 167](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-167-multiplicity-before-geometry.md), §§167.1–3, develops the dependence of a unit on its comparison. [Addendum 233](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-233-mathematics-before-occupancy.md), §233.1, distinguishes a possible member from a tally of its appearances.
