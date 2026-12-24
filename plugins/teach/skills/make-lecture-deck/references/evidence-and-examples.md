# Evidence, examples and teaching content

## Research and claims

Use one strong study when one is sufficient. Choose a task the audience can understand, preferably surprising and directly relevant. Explain the study in everyday language: what the researchers did, what changed (and what stayed constant), what was measured, the result, and its limitation. The audience has not read the paper.

- Prefer primary research, official model/system documentation, original statistics or benchmark reports, credible reporting and company case studies that specify metrics. Verify current model names, dates, prices, releases, limits, and features from live sources. Do not assume a codename or model family relationship is real simply because it sounds plausible.
- Cite empirical claims right next to their numbers, or clearly below their individual graph, not one ambiguous citation spanning unrelated findings. Use concise author/year or publisher/date labels with links. Put general slide-level references at the bottom only when they clearly support the whole slide. For common knowledge or illustrative teaching diagrams that do not make a specific empirical claim, don't clutter the slide with unnecessary sources. Source portraits, photographs, and memes separately.
- Distinguish absolute vs relative change, percentage points vs percentages, normalized scores vs success rate, estimated cost vs measured cost, and benchmark task duration vs actual agent run time. Label illustrative or simulated values visibly when learners might mistake them for data. State material limitations near the claim; longer methodology can go into notes. Don't overstate results or extrapolate a narrow study to all of AI.
- Find a clear comparison with an interpretable baseline. Read the actual result table/figure, not just an abstract's headline range. For a result such as 17–33% across several products, identify the product and value for each, chart them against a shared scale, and include a tested baseline if the study provides one. If only the range is supported, name what varies and use the range honestly; do not invent disaggregated values. Avoid duplicate accomplishments, unexplained ranges, contradictory labels and false balance. Color only genuinely strong or weak outcomes. If a claim can't be verified, qualify or drop it and tell the user when that matters.
- For a famous person's views, verify exact words in a primary statement or reliable reporting. Date and attribute them. Separate a paraphrase of reported beliefs from a direct quotation. Never invent a quote or imply a person said more than the source supports.

## Concrete examples

Use a scenario familiar to professionals (invoice reminders, leave-policy questions, insurance claims, customer journeys, operational reports). Choose one and reuse it to show how different methods work, rather than switching to a different domain for every slide.

Examples worth adapting:
- Model building: school-to-university (learning broad knowledge) → job training (instruction examples and feedback/rewards) → actual work (inference). Show a small next-token distribution, a real simple instruction example (summarization), a reward comparison, and what the model produces at inference. These are teaching analogies, not literal equivalences.
- Distillation: same input goes to teacher and student; show the student's output or probabilities before and after learning from the teacher. Explain what happens rather than displaying only arrows. Do not assert undocumented model genealogy, training sizes, or that every smaller model is distilled directly from a particular bigger model.
- Context: a prompt gives the task; context supplies the information. For RAG (Retrieval-Augmented Generation), demonstrate retrieval, the augmented question + relevant data, then the grounded answer. Retrieval can bring in files, data or tool results; context engineering also includes rules, memory, skills, state and context management. Not every kind of context is strictly RAG.
- Harness: the software around the model coordinates context, skills, tools, reasoning/retry loops, checks, permissions and stopping. Skills are reusable procedural knowledge, not model training. Context can include domain knowledge. Illustrate a guardrail with a concrete example like asking before sending. Distinguish the harness, the model, the user-facing agent and the workflow. Explain both UI/computer-use work and API/MCP-based work; MCP is a standard interface for discovering and invoking supported tools/resources rather than a substitute for the underlying service's API.
- Alignment: instruction tuning and reinforcement learning may be used in post-training. Don't collapse alignment into only reinforcement learning or mix it up with RAG.
- Graph engineering: defined branches, steps, retries, execution rules, human reviews; more predictable, not necessarily fully deterministic LLM outputs. Don't classify personal agents as a type of graph engineering solely because they are agents.
- Recursive self-improvement: AI helps develop a successor model, potentially speeding future cycles. Distinguish human-directed AI-assisted R&D from independently improving AI; a specific numerical research speedup is not a guaranteed whole-model gain. Label hypothetical future diagrams and cite real reported examples.

These are examples of how to teach mechanics and maintain conceptual boundaries, not a fixed syllabus or a list of facts to assume are always true.

## Case studies

Prefer a real case with a consequential job and a measurable outcome: a claim assessed, debt collected, a booking completed, a supplier negotiation, an operational report produced. Explain what the customer or employee actually did before and after, which step the AI performed, what remained human, and the observed outcome or honest limitation. Use 2–3 key numbers at most rather than a whole company profile. For medical, financial, legal and safety outcomes, be especially precise; avoid translating an illustrative exercise into actual professional advice.

## Use cases and workshop

For a lecture about applying AI to a business, a useful progression is:
1. Map a customer or employee journey; estimate pain in time/cost/effort where possible.
2. Plot tasks by effort and repeatability, then identify valuable ones; check feasibility, risk, and the need for human judgment.
3. Select the simplest solution that works. Rules or ordinary software may be sufficient. Increase autonomy only when the problem benefits from it.

End with a copy-ready, learner-facing activity. For example, a single prompt asking the AI to act as a use-case coach, ask one question at a time, guide the learner through steps 1–3, and verify each step before proceeding. Customize the task and details to the lesson. Don't put teacher-facing instructions into learner materials. Use a real exercise file when supplied, and keep instructions easy to follow without the teacher.

## Using feedback

If a student-facing phrase provokes "I don't understand", replace it with a concrete everyday example, not a near-synonym. A question asking why a citation or number appears means it may need a direct label or clarification. "One paragraph" means one paragraph; "one study" means one study; "don't give answers yet" means stop at the question. When a request conflicts with verifiable evidence, explain the distinction and use accurate wording. Learn general preferences with permission; do not publish a private deck, messages, or source material in a public repository.
