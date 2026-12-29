# Artificial Intelligence and Scientific Comparison {#sec-artificial-intelligence-and-science}

I gave a machine permission to specify 73 places in a row of 232. Its most useful answer was a request for 117.

I had asked it to distinguish two rules. The rules disagreed about how complete returns could be arranged together. Each question began with a fresh row. The machine could fill any of the permitted places and ask whether I could finish the row. It could keep my answer and use it in choosing the next question.

Why would the machine ask me to change the experiment?

## An unlimited number of questions

Each place is to contain a return of two switches. One switch changes at a time. Each changes four times. Every assignment of the two switches must appear. One such return visits

$$
00,\ 01,\ 11,\ 10,\ 11,\ 01,\ 11,\ 10
$$

and the eighth change restores $00$. Call this return $Q$. Choose the beginning anywhere on the cycle.

Under one rule every place may be filled separately. Under the other each return requires a partner obtained by complementing both switches throughout, allowing a change of starting point. The partner of a valid return is valid.

Through 116 prescribed places I can always put a partner for each prescribed return in a vacant place. The remaining number of places is even. I can fill them in pairs. Every permitted question therefore receives the same answer under both rules. After identical answers the same procedure can choose the same next question. We can repeat the argument through any finite inquiry, fixing the draws if the procedure uses chance.

Now prescribe 117 copies of $Q$. Each visits $11$ three times and $00$ once. Complementation exchanges those counts. No two copies can be partners. Only 115 places remain. Separate placement succeeds and pairing fails.

In three fresh sessions of the same model, all three requests were for 117 places. The experimental record appears in Addendum 216. The proof of minimality above would stand if all three sessions had failed. Their success is an observation about what happened under a particular instruction and set of permissions.

## Comparing two derivations

The same issue arises when an AI system reports agreement between two scientific accounts. What was each allowed to take for granted?

Take the five regions of Chapter 36. One region has local class 2 and four have class 1. For a given exceptional position we counted sixteen distinct arrangements, giving eighty in all. I will give two investigators different starting points.

The first receives the local multiplicities and the complete admission rule. For a selected region the counts of completions per local arrangement are 32 and 16. Assume the retained levels differ by the log of their ratio. Translate the arrangement forward one position per interval. The sum of squared neighboring differences is $2(\ln 2)^2$.

The second receives a profile of five numbers. Four are equal. The fifth is lower by $\ln 2$. The profile translates by one position per interval. The investigator subtracts the value immediately behind each number and squares the result. Only the two edges of the exceptional position contribute, so the same sum follows.

| Question | First account | Second account |
|:---|:---|:---|
| How many admitted arrangements? | 80 | Unspecified |
| Why a step of magnitude $\ln 2$? | Ratio of completions and a retention rule | Supplied profile |
| Why does it advance? | Specified shift | Specified shift |
| What preserves the squared sum? | Translation | Translation |

If the test concerns the sum alone, the second account is economical. If it concerns what happens when I change the admissible pairs, the second investigator needs another measurement or another rule.

## Ask R²D the harder question

Change the number of local realizations of the ordinary class from two to three. Retain one exceptional realization, four ordinary regions and the free pairing of the ordinary alternatives. There are now $5\cdot3^4=405$ complete arrangements. For a selected region there are $3^4=81$ completions of the exceptional realization and $4\cdot3^3=108$ of each ordinary one. With the same retention assignment, the step magnitude becomes $\ln(4/3)$ and the squared sum becomes $2[\ln(4/3)]^2$.

The profile calculation could accommodate that value if supplied with the new step. Can we measure separately the change in the local catalogue and the change in retained contrast? To use this comparison as a physical prediction we must identify realizations that can actually be varied in this way. And to explain why radiation travels outward we still have to select the forward shift. Both investigators were handed that choice.

I would put four questions to a proposed scientific account, including my own. What does it preserve? What did it introduce to do so? What does it leave open? Which comparison could decide the remaining question?

## What did our collaboration add?

When an AI system and I agree on the result of a calculation, we may have preserved the same error in the premises. A formal proof can establish which result follows from those premises. A second formulation can reveal that we supplied something twice, or that a premise we considered necessary can be omitted. An experimental comparison may require changing what either of us was permitted to ask.

For a prospective test of the collaboration, give the same initial record to several investigators. Let some work separately and others exchange suggestions with a machine. Require a proposed additional measurement and predictions under both competing accounts before revealing its result. Keep the permissions and resources of each investigator in the record. A new question is especially valuable when we can prove why the earlier questions could never have answered it.

The number 117 interested me because it measured exactly what I had withheld. What would be the corresponding change of permission in a laboratory where both explanations have already accommodated every observation I have made?

## Sources and further reading {.unnumbered}

[Addendum 216](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-216-who-is-taking-the-turing-test.md), §§216.2–4, gives the questions, theorem and three-session comparison. [Addendum 217](https://github.com/r2dscience/r2d-canon-publication/blob/292a2ca3ceee8a6962ac679f04bd7b90026c756c/addenda/addendum-217-what-must-different-intelligences-agree-upon.md), §§217.9–13, develops the tests of collaboration and scientific accounts. The comparison with three ordinary alternatives extends the finite construction in Chapter 36. The author’s note on method describes the use of AI in preparing this book.
