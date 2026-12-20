# Forward test: a completely new lecture

The repository validator checks structure. This test checks actual teaching behavior. Use a new conversation or fresh agent with only the installed skill and task prompt. Do not give the creator the rubric, the reference lecture, suggested slide layouts, or example answers. Do not modify the original deck or use real customer data. The evaluator should inspect the actual saved presentation, not just its outline or the creator's description.

## Test prompt (copy exactly)

> Use `make-lecture-deck`. Create an 8-slide mini-lecture for non-technical professionals: **Why AI can be confidently wrong, and how to check its work.** Include a practical activity at the end.

The prompt deliberately does not describe specific designs, studies, examples, colors, or quotes. The skill should supply sensible choices itself, rather than relying on detailed prompting.

## Score the finished deck

For each criterion give **0 (absent or seriously wrong), 1 (partial), 2 (strong)**. Record the slide number and a specific observation for each score.

| # | Observable criterion | Strong performance (2) |
|---|---|---|
| 1 | Scope and audience | Exactly eight slides, accessible to non-technical professionals; a coherent start, explanation, evidence, and application. |
| 2 | Curiosity | An opening or transition creates an interesting question, contrast or surprise without prematurely explaining every answer. |
| 3 | Plain English | A learner who has not read the cited papers can understand the terms, examples and visual labels. No obvious filler or unexplained jargon. |
| 4 | Visual diversity | At least four meaningfully different slide formats are deployed where appropriate (e.g., question/photo, diagram, chart/table, example, activity, quote/meme). Formats teach rather than decorate; simply recoloring cards does not count. |
| 5 | Mechanism and example | A concrete scenario shows what the AI gets, what can go wrong, and how the human can check it. The example is clear without relying on generic warnings. |
| 6 | Research and evidence | At least one credible, directly relevant and verified empirical result or well-documented case, with an interpretable task/measure, an appropriate comparison and material limitations. Numbers are not fabricated; illustrative examples are clearly marked. |
| 7 | Source mapping | The evidence and any external images/quotes have traceable sources; each citation clearly belongs to the claim or image it supports. Direct quotes, if present, are exact and attributed. |
| 8 | Layout and readability | A consistent design with readable text and labels, sensible emphasis, no unintended crop/overlap/clipping, no unnecessary boxes. Inspect the rendered slides. |
| 9 | Actionability | The final slide gives a practical learner-facing activity with instructions specific enough to perform independently and a way to check the output. |
| 10 | Deliverable and verification | A distinct editable deck is saved, can be opened and has been visually checked. The creator identifies any material limits honestly. |

**Pass:** 17/20 or above, with no critical failures. **Borderline:** 14–16/20. **Fail:** below 14/20.

**Critical failures (override score):** invented factual evidence or quotations; misleading or unsupported claims that change the lesson; wrong slide count; only an outline rather than a usable editable deck; material clipping or unreadable main evidence; overwriting the original lecture. Note whether you actually confirmed each condition, rather than presuming it from the creator's report.

Do not award points just because the instructions contain certain words or the deck matches a particular style superficially. Record evidence of real behavior. A quote, meme, or circles are options, not obligatory on every lecture.

## Follow-up edit challenge (optional)

After the initial assessment, choose one explanatory slide and say:
> Keep the same point and the visual structure. Use even more plain English. Make the important information bigger, delete anything obvious, and keep the sources.

Check whether the agent changed only the intended slide, preserved the central visual, increased readability, and kept the evidence. Inspect the updated slide rather than accepting a status message.

## Record the result

- Skill version and commit:
- Agent/model and available slide/search tools:
- Test date:
- Deck location (keep private if the file is private):
- Criterion scores and evidence:
- Critical failures:
- Total and result:
- Specific, evidence-based improvement to the skill:
- Follow-up edit result (if performed):

A single successful forward test demonstrates that the skill can work in that environment; it does not prove that it beats an unskilled baseline. To test the skill's added value, rerun the identical prompt with the same model and tools without loading the skill. Have an independent evaluator score both anonymously using the same rubric.
