# The Science of Possibility

**A Boundary-First Reconstruction of Science**  
Josh E. Baker · Author review edition · 28 December 2026

*What must nature preserve as it changes?*

A muscle holds a weight while successive attachments bear the load. Counting the attachments tells us something about the muscle. What would we have to preserve in that count to know how many times the weight was lifted?

[Preface](preface.md) · [A Reader’s Guide](index.md) · [A Note on Method and Artificial Intelligence](note-on-method.md)

The book develops Recursively Realized Distinguishability (R²D) in eight parts. For the experimental argument, follow Chapters 1, 2, 7, 11 and 23. For the counting argument, start at Chapter 5. Chapters 9–12 use one construction to examine the six realization postulates. Chapter 52 returns to the muscle experiment and proposes a test.

## Contents

### Part I — The Experimental Origin of R²D

1. [What Determines the Force of a Muscle?](part-01/01-molecular-mechanisms.md)
2. [What Did Boltzmann Count?](part-01/02-boltzmann.md)
3. [The Observational Inversion](part-01/03-observational-inversion.md)
4. [Possibility Before Probability](part-01/04-possibility-before-probability.md)

### Part II — Recursive Replacement and Realization

5. [A Boundary Defines a Count](part-02/05-boundary-defines-count.md)
6. [What Counts as One Replacement?](part-02/06-one-replacement.md)
7. [What Must a Reading Preserve?](part-02/07-what-must-a-reading-preserve.md)
8. [The Landscape of Possibility](part-02/08-landscape-of-possibility.md)
9. [Occurrence, Occupancy and Retention](part-02/09-occurrence-occupancy-retention.md)
10. [The Thermodynamic Turbine](part-02/10-thermodynamic-turbine.md)
11. [The R²D Law](part-02/11-r2d-law.md)
12. [The Second Law and Renewal](part-02/12-second-law-and-renewal.md)

### Part III — Geometry, Clocks and Physical Readings

13. [The Organizing Background](part-03/13-organizing-background.md)
14. [Agreement, Area and Angle](part-03/14-agreement-area-angle.md)
15. [Correspondence, Dimension and Depth](part-03/15-correspondence-dimension-depth.md)
16. [What Makes a Return a Clock?](part-03/16-return-clock.md)
17. [Space, Time and Direction](part-03/17-space-time-direction.md)
18. [Motion and Velocity](part-03/18-motion-and-velocity.md)
19. [Energy, Force and Mass](part-03/19-energy-force-mass.md)
20. [The Two Horizons and Physical Projection](part-03/20-two-horizons.md)

### Part IV — Thermodynamics and Life

21. [Statistical Mechanics](part-04/21-statistical-mechanics.md)
22. [Chemical Thermodynamics](part-04/22-chemical-thermodynamics.md)
23. [The Form of Muscle](part-04/23-the-form-of-muscle.md)
24. [Protein Folding](part-04/24-protein-folding.md)
25. [Biological Function](part-04/25-biological-function.md)
26. [Life and Evolution](part-04/26-life-and-evolution.md)

### Part V — Mechanics and Continuous Descriptions

27. [Motion Before the Moving Object](part-05/27-motion-before-the-moving-object.md)
28. [What Sustains Oscillation?](part-05/28-what-sustains-oscillation.md)
29. [Hamiltonian Mechanics](part-05/29-hamiltonian-mechanics.md)
30. [Fluid Mechanics](part-05/30-fluid-mechanics.md)
31. [The Limits of a Continuum](part-05/31-the-limits-of-a-continuum.md)

### Part VI — Quantum Comparisons and Atomic Form

32. [The Quantum Horizon](part-06/32-quantum-horizon.md)
33. [Blackbody Radiation](part-06/33-blackbody-radiation.md)
34. [States and Measurement](part-06/34-states-and-measurement.md)
35. [Interference and Entanglement](part-06/35-interference-and-entanglement.md)
36. [Electromagnetism](part-06/36-electromagnetism.md)
37. [The Angular Form of an Orbital](part-06/37-angular-form.md)
38. [The Radial Form of an Orbital](part-06/38-radial-form.md)
39. [Spin, Joint Occupation and Exclusion](part-06/39-spin-and-exclusion.md)

### Part VII — Gravitation and Cosmology

40. [The Gravitational Horizon](part-07/40-gravitational-horizon.md)
41. [Mass and Relativity](part-07/41-mass-and-relativity.md)
42. [Gravity and Geometry](part-07/42-gravity-and-geometry.md)
43. [The Form of an Orbit](part-07/43-form-of-an-orbit.md)
44. [When the Moon Returns](part-07/44-when-the-moon-returns.md)
45. [Black Holes and the Quarter](part-07/45-black-holes-and-the-quarter.md)
46. [Cosmology and the Capacity of an Area](part-07/46-cosmology-capacity-of-an-area.md)
47. [The Quantum–Gravitational Relation](part-07/47-quantum-gravitational-relation.md)

### Part VIII — Knowledge and Scientific Comparison

48. [What Computation Preserves](part-08/48-what-computation-preserves.md)
49. [Decision and Control](part-08/49-decision-and-control.md)
50. [Experience and Consciousness](part-08/50-experience-and-consciousness.md)
51. [Artificial Intelligence and Scientific Comparison](part-08/51-artificial-intelligence.md)
52. [The R²D Research Program](part-08/52-research-program.md)

## Using the reference

[Terminology](terminology.md) · [Equation register](equation-register.md) · [Source register and revision policy](source-register.md)

The [R²D Canon](https://github.com/r2dscience/r2d-canon-publication/tree/292a2ca3ceee8a6962ac679f04bd7b90026c756c) is the controlling technical record during author review. This manuscript incorporates selected results through Addendum 241. The source register identifies the exact revisions of the canon and the [Lean proofs](https://github.com/r2dscience/r2d-lean/tree/beedd632551a0f31c8a2ea2f885f21a2ef05dacc). The chapter notes distinguish what a counting argument establishes, what R²D postulates, which measurements enter a calibration and which tests remain open.

## Reading and checking the book

The chapters are Markdown sources. Quarto resolves the equation references and supplies the chapter numbers. To build the complete book from the repository root, use Quarto and a TeX installation for the PDF.

~~~sh
quarto render --to html
quarto render --to pdf
~~~

The HTML entry point is `_book/index.html`. The PDF is `_book/The-Science-of-Possibility.pdf`. The project retains LuaLaTeX as its default. The review proof used Quarto 1.10.18 and XeLaTeX.

To check chapter order, equation labels, local links, figures and selected numerical examples, run the following command with Python 3.10 or later. The checks use only the standard library.

~~~sh
python3 checks/validate_book.py
~~~

The five example programs can also be run independently. They cover the opening experiments and counts, recursive replacement, geometry and gravitation, thermal and mechanical examples, and quantum comparisons and knowledge. They test the stated finite constructions and arithmetic. Physical assignments require the evidence and controls discussed in the chapters.
