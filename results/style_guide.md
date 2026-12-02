# Style guide

Source: the updated ICCIT manuscript (Paper-2079), read for writing pattern only. Nothing here reuses its sentences, numbers, figures or claims. The notes describe moves, rhythm and structure, then turn them into paragraph templates for our BlockSys paper.

## Overall voice

- Argument first, inventory second. Every section opens by saying what it will establish, then delivers it. Description of components always comes after the reason the component exists.
- Mixed sentence length. Long, dense sentences carry the evidence; very short sentences (four to ten words) land the point that the long ones set up. A short sentence often closes a paragraph or opens a pivot.
- Claims are scoped explicitly. The text says what is guaranteed and what is not, often in the same paragraph, and keeps a separate, plainly labelled statement of what the paper does not do.
- Numbers from prior work appear one per citation, attached to the author name, never as a pile of figures in one sentence.
- First person plural for the authors' choices ("we fix", "we hold"), with the reason attached in the same sentence.

## Paragraph length

- Most body paragraphs run four to seven sentences. Related-work paragraphs run longer (seven to ten) because they chain several citations, then close with one synthesis sentence.
- Method subsections use short labelled paragraphs (two to five sentences each) introduced by bold run-in labels, which keeps each idea separate and scannable.
- One-sentence paragraphs are rare and reserved for a transition into a proposition or a section roadmap.

## The what, why, how pattern

Each component or design decision is presented in three beats, usually as run-in headings:

1. What it is for: one or two sentences naming the job of the part, stated as a goal rather than a mechanism.
2. Why it is built this way: a link back to a numbered principle or to a specific prior finding, so the reader can judge the design against its own rationale.
3. How it works: the mechanism, with notation, an equation if needed, and every free parameter given a value plus a one-clause justification.

A single running example threads through all components, so each "what" is immediately shown on the same concrete case before the "how".

## How each section opens

- Abstract: stakes in one sentence, the missing capability in one, the obvious candidate and why it falls short in one or two, then "we present" with the parts listed, the strongest property, and a final sentence that states the scope honestly.
- Introduction: opens on the decision or problem as a reader would meet it, not on the technology. The second paragraph grounds the setting with sourced facts. The third tests the obvious solution against prior evidence. Then a single sentence states the gap precisely ("no existing system does A, B and C together"), followed by a reframing of the real question, the contribution list (enumerated with ordinal words), and a one-sentence roadmap.
- Related work: each paragraph opens with a verdict about a body of work, not with a citation. Citations then support the verdict in sequence. The paragraph ends with what the verdict leaves open. The section ends with an explicit numbered list of gaps that map one to one onto the paper's contributions.
- Method: opens with a short roadmap of its own subsections and introduces the running example. Design principles come before any component, each tied to a finding from related work.
- Formal or analytical subsection: opens by saying how many statements follow and why only those need proof. Each proposition is followed by a paragraph on what it buys and where it stops.
- Evaluation: opens by saying what the section specifies and whether it has been run. Then construction of the data, then metrics, then the statistical plan with tests and corrections named.
- Conclusion: restates the contribution in one sentence that names the type of contribution (design, measurement, protocol), lists the testable consequences, and ends with concrete next steps.

## How results and limitations are introduced

- Expected effects are stated as predictions before any measurement ("the model predicts that X is near zero once Y is on"), which makes the later result read as a test rather than a description.
- Each guarantee or result is followed by its cost or boundary in the next paragraph (what it costs, what it does not cover, what it depends on).
- Limitations appear in a short labelled run-in paragraph ("Scope and limitations:") placed at the end of the evaluation section, written bluntly in two or three sentences, and repeated briefly in the conclusion.

## How tables and figures are referenced

- Every table and figure is referenced in the text before it appears, often both in one sentence that says what each shows ("Fig. N shows the flow and Table M what each stage reads and returns").
- Tables are named by their role, not their content dump: the sentence tells the reader what to look for.
- Table captions are descriptive full phrases in small capitals in that venue; for LNCS we keep captions above tables and below figures, short, without a final period when not a full sentence.
- Tables are small and dense (a handful of rows), used to fix an interface or show a sample of rules; the full set is deferred to released material.

## Templates for our paper (paragraph moves)

Abstract (one paragraph, about 200 words)
1. The decision at stake when a blockchain accepts a label from model validators, and why a wrong accept is costly.
2. What the field assumes (independent validators, majority quorums).
3. Why that assumption is untested for local open-weight models.
4. What we did (pre-registered measurement, builds, runtimes, tasks, quorum grid, sizing rules, confirmation sets).
5. The two or three headline findings with one number each.
6. Scope: what the study does not show.

Introduction
1. Problem as an operator meets it (an oracle committee must decide whether to accept a label).
2. Why it matters now (model validators proposed in practice), with one or two sourced facts.
3. The obvious approach (add more validators, take a majority) and the hidden assumption (independent errors).
4. Gap sentence: no study measures error dependence across local builds and turns it into quorum sizing.
5. Reframed question: how many validators of which kinds are needed for a target wrong-accept rate.
6. Contributions, enumerated (measurement, sizing rules with confirmation, price of decentralization, on-chain cost).
7. Roadmap.

Background and related work (three paragraphs)
1. Verdict on AI or LLM oracles in blockchain, then citations, then what is missing.
2. Verdict on voting and BFT quorum assumptions, then citations, then what independence buys and what it hides.
3. Verdict on ensemble diversity and correlated errors in ML and NLI, then citations, then the open question for local builds and for Bangla.
4. Closing list of gaps mapped to contributions.

System and threat model
1. What the committee does (commit, reveal, finalize) and its outcomes (correct accept, wrong accept, no quorum).
2. Why this model (matches common oracle designs), with the adversary defined in one sentence.
3. How the outcome is computed (notation for n, q, f, labels), one equation.

Experimental setup
1. What is measured and why (pre-registration and frozen files first).
2. Builds, runtimes and replica variants, as a small table referenced before it appears.
3. Tasks and item sets (original, dev, fresh), with disjointness stated.
4. Composition types and grid, and the metric.

Results (one subsection per question)
1. Open with the prediction made before measurement.
2. State the result with one number and its interval, referencing the table.
3. The cost or boundary of the result.
4. One short sentence that lands the takeaway.

Discussion and limitations
1. What the findings mean for someone sizing a committee.
2. Labelled limitations paragraph, two to four blunt sentences (exploratory parts, item sets, model set, single hardware).

Conclusion
1. Contribution type in one sentence.
2. Testable consequences.
3. Next steps.
