# Protein Folding {#sec-protein-folding}

Eight sites on a protein are to be joined in pairs. Each site must have exactly one partner. How many ways can I make the four links?

Take the first site and choose any of the other seven. Take the first site still free and choose among the five remaining partners. Repeat. There are $7\cdot5\cdot3\cdot1=105$ pairings. We counted each once because we always started the next pair at the first available site.

Christian Anfinsen opened his Nobel lecture with this comparison. The four disulfide bonds of bovine pancreatic ribonuclease had been reduced. In refolding to its native structure the chain recovered a particular pairing of the eight sites. The answer 105 tells us how many ways to complete the drawing. What would we have to count to explain the recovery of the active protein?

## What belongs in the count?

A pairing on paper can bring together two sites that a chain in a specified conformation keeps far apart. A chain can retain its four bonds while other parts move. Its exposed groups can exchange partners with the solvent. What we call one structure already admits many substitutions.

Anfinsen’s thermodynamic formulation explicitly included the environment in which the sequence folds. I want to take seriously the difference between drawing the protein and defining the system whose free energy we are measuring. In R²D the latter relationship has organizing priority. It determines which changes of chain, solvent and associated molecules can occur together while preserving what we call the folded state.

Specify two experimentally distinguishable classes, folded $F$ and unfolded $U$. Keep the same test for class membership across preparations. Let $W_F,W_U$ count local conformations and $\Theta_F,\Theta_U$ count complete compatible realizations. The mean extension per conformation is $K_i=\Theta_i/W_i$. For positive counts,

$$
\ln\frac{\Theta_F}{\Theta_U}=\ln\frac{W_F}{W_U}+\ln\frac{K_F}{K_U}.
$$ {#eq-fold-count}

Imagine a chain with two distinguishable folded conformations and twenty unfolded ones. Give it the following two possible environments. These are constructed counts.

| Environment | $K_F$ | $K_U$ | $\Theta_F$ | $\Theta_U$ | Folded share |
|:---|---:|---:|---:|---:|---:|
| A | 100 | 2 | 200 | 40 | $5/6$ |
| B | 10 | 5 | 20 | 100 | $1/6$ |

The local count favors the unfolded class tenfold in both. In A the folded class admits so many more completions per conformation that it has five times the complete support. In B it has one fifth. The final column weights every complete possibility equally. No assumption that all folded conformations admit the same number of solvent arrangements was needed to compute it.

## The midpoint of a denaturation curve

In a two-class equilibrium comparison at fixed temperature and pressure, let $G_i^{\mathrm{th}}$ be the Gibbs free energy per system of class $i$, including its internal multiplicity and compatible environment. Then

$$
\frac{p_F}{p_U}=\exp\left(-\frac{\Delta G_{UF}^{\mathrm{th}}}{k_BT}\right),\qquad
\Delta G_{UF}^{\mathrm{th}}=G_F^{\mathrm{th}}-G_U^{\mathrm{th}}.
$$ {#eq-fold-thermal}

Here $p_F$ and $p_U$ are the equilibrium probabilities. If the complete weights in the table are realized in this equilibrium comparison, the inferred differences are $-k_BT\ln5$ and $+k_BT\ln5$. At a midpoint where both classes are equally populated, the difference would vanish. The local ratio could still be one tenth. A tenfold ratio of mean extensions would compensate it exactly.

Thus even the point at which a denaturation curve passes through one half can measure an agreement between two quite unequal comparisons. We could change the midpoint by changing the solvent. A mutation could also change which local conformations belong to each class. A fit of the free-energy difference alone cannot separate these changes.

## Two ways of remaining folded

Give the two folded conformations names $f_1$ and $f_2$. Suppose a structural probe reads both as $F$. A second comparison distinguishes which ligand can bind while the protein remains in that class. In a model with two ligands, let $f_1$ admit the first alone and $f_2$ the second alone. Consider two preparations with the same folded fraction. Among the folded members of one, three quarters occupy $f_1$. In the other, one quarter do.

If I could capture every compatible member with the first ligand before interconversion, I would recover three quarters of the first folded population and one quarter of the second. The second ligand would reverse the comparison. If I measured only the sum of the two captures in separate matched samples, I would again find agreement.

This is the continuation test of Chapter 7. A fold defined by the original probe can be fully adequate for reporting denaturation. To anticipate the response to either ligand, the two folded conformations must be distinguished somewhere in the preparation.

## What I would measure

For a reversible preparation, vary the solvent history and bring both samples to common final conditions. Check the intact chain, concentration, temperature, solvent composition and the original structural signal. Use matched aliquots for the two ligand challenges at a specified delay. Independently establish the times over which the two conformations exchange and over which capture occurs. Rapid interconversion could erase the distinction before either measurement. A ligand that itself drives the conversion would change the question.

If the initial responses differ, follow the contrast as a function of delay. Loss of the contrast with a stable folded fraction would give us a way to read an exchange within the very class that the first measurement counts as one. Persistence would warrant looking for another conserved difference, including a chemical modification.

When I assay an enzyme after it refolds, I am already asking a question about its participation in a further change. Let the protein now return to the same structural class many times. What has it done to the solution?

## Sources and further reading {.unnumbered}

C. B. Anfinsen, [Nobel lecture, 1972](https://www.nobelprize.org/uploads/2018/06/anfinsen-lecture.pdf), opening discussion and Figure 1. [Canon, Part II](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/canon/part-ii.md), §§15.3–15.15, develops solvent compatibility and binding. [Addendum 186](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md), §§186.1–4, gives the continuation criterion. [Addendum 201](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-201-geometry-matter-and-motion.md), §§201.3–5, distinguishes a change within an occupied class from a change of its occupancy.
