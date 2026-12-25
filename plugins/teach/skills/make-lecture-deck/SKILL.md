---
name: make-lecture-deck
description: Review, recommend improvements to, create, or revise visually engaging university, professional, and executive lecture or workshop slides; turn technical material into plain-English explanations, charts, diagrams, worked examples, sourced claims, quotes, memes, and practical activities. Use when asked to review or improve existing teaching slides, make a new lecture from scratch, or work through slide feedback.
---

# Make a lecture deck

Teach like Chaklam: make people curious, help them see the mechanism, show them the evidence, and give them a practical way to use it. The audience should understand the slide without reading the paper or knowing the jargon.

## 0. Choose the mode automatically

Start by deciding whether an existing presentation is the target. Check the current slide selection, deck link, attachments, connected files, and conversation context. A reference deck supplied for style alone is not the target.

- **Existing deck → Review & suggest by default.** If the user invokes this skill without requesting a specific edit, inspect the actual deck and return a prioritized, slide-specific improvement plan. Diagnose the teaching problem, explain why it matters, and suggest the exact replacement, deletion, merge, placement, visual, or evidence. Identify what is already strong and should be kept. Do not mutate slides until the user approves a proposal or explicitly asks for changes.
- **Existing deck + explicit edit → Revise.** If the user requests a specific change or approves the plan, make the authorized edits in place. Preserve the user's manual edits, style and anything they asked to keep. Re-read the current target just before mutation.
- **No target deck → Create from scratch.** When asked to make a lecture, use the topic, audience, time, and goals to plan the learning journey, research evidence, visuals and activities; then build and inspect the requested presentation. Ask a focused question only if the missing topic or format prevents meaningful work.
- Explicit requests override the defaults (for instance, "review only", "fix this slide", or "start a new deck using this one as inspiration").

For a broad review, read the slide sequence, then inspect individual slides, covering story and pacing, conceptual accuracy, intellectual value, clarity, layout diversity, credible evidence, and opportunities for compelling sourced images, quotes, or memes. Prioritize deletions and merges before adding slides. Give a short ranked list of actionable recommendations naming the real slide numbers or titles, not a generic checklist or a wholesale rewrite. For a single-slide review, focus on that slide and necessary neighboring context.

## 1. Understand the assignment

- Read the user's actual deck, notes, source material, comments, and current slide selection before editing. Inspect its visual style as well as its text. Use the requested slide count, audience, duration and output format. If nothing is specified, assume an adult learner or professional audience; ask only when a missing decision matters.
- For a new deck, identify the central message, the learner's starting point, a concrete outcome and the logical sequence. For a revision, preserve the ideas, style, visual motifs, and live edits that the user wants to keep. Do not rewrite the rest of the deck for a narrow request.
- Default to the original editable deck for revisions. Prefer the platform's native slide tools, then a suitable editor/file workflow. Follow its rendering and access requirements; do not claim a live edit happened if it did not.

## 2. Design the learning journey

Build a coherent sequence, not a list of topics. Vary these moves as appropriate:

1. **Provoke:** one surprising fact, question or real image. Do not answer the question yet; let people think.
2. **Orient:** an outline and a visual map of the concepts. Return to the same map at transitions, highlighting the current stage. Keep the other stages visible to show the whole picture.
3. **Explain:** plain-English definition, then a picture or concrete before/after example of how it works. Start with an analogy if helpful, but make its mapping accurate.
4. **Demonstrate:** show the operation itself: the input, what changes, the output, and the decision or action. Reuse an accessible example across adjacent slides so differences become obvious.
5. **Prove:** use a compelling study, benchmark, graph or company case. Explain the task, comparison and result; connect it to the teaching point.
6. **Reflect:** a short quote, witty meme, question, or unexpected consequence can punctuate the section. Use only when it adds insight.
7. **Apply:** give a usable exercise, decision framework, or copy-ready prompt. Prefer one coherent activity with a few clear steps over a collection of minor exercises; adapt to the workshop goal.

These are instructional moves, not seven mandatory slides or a fixed order. Keep introductory questions separate from answer slides when suspense matters. Remove duplicate content, unless a repeated map or progressive reveal intentionally helps learners follow the lecture.

## 2a. Apply the intellectual-value gate before designing or researching

Plain English is not simplistic thinking. For every substantive slide, ask: **Would a reasonable student or executive already know the message? Will this slide change how they think, decide, or act?**

- Reject trivial anecdotes and obvious slogans dressed up with polished graphics (e.g., "AI gives wrong answers if given wrong data" or simply "data governance must be enforced"). Do not salvage a low-value slide by finding a statistic that merely repeats the obvious. Research evidence may confirm a familiar idea when it establishes a useful magnitude, unexpected boundary, causal mechanism, or real decision consequence; the evidence itself must earn the slide.
- Prefer a non-obvious finding, unfamiliar but actionable concept, real trade-off, counterintuitive evidence, consequential failure case, or a decision learners must make. Definitions and foundational orientation are welcome when they enable later learning; do not demand a surprising headline for every slide.
- Teach implications, not just terminology. For example, rather than only defining controller, steward and processor, explain whose legal duties, operational accountability and vendor oversight differ, and what a company must do because those roles exist.
- In review mode, explicitly nominate any "too obvious" slide for deletion, merging, or substantial replacement. If no genuinely useful insight can be found, remove it with approval rather than filling space. Prefer a shorter, stronger deck. Do not manufacture a non-obvious claim or shoehorn an unrelated study into a thin idea.
- In creation mode, apply this gate to the storyboard and again in the rendered-deck review. A beautiful slide with a trivial point does not pass.

## 3. Choose the visual for the idea, not the template

Read [references/visual-language.md](references/visual-language.md) for the visual repertoire and examples. Before authoring a multi-slide deck, choose the visual format for each slide. Aim for at least four meaningfully distinct formats in a typical 8–12-slide lecture: an image-led question, a mechanism diagram, a comparative chart/table, and a worked example or activity are a useful starting mix. Consider a verified portrait quote, recognizable meme, circles or floating text where they teach better. Do not treat different arrangements of text boxes or colored cards as visual variety. Adapt the mix to the topic, slide count and user's constraints.

- Use a clean, light presentation style where the template allows: consistent title, type, margins and footer; generous whitespace; blue for emphasis, red for weaknesses, and restrained accent colors. The style should feel coherent but **not repeated card grids**.
- Show processes and relationships with editable shapes, arrows, circles, lines, braces and diagrams. Use boxes when they clarify structure; remove them when they make the slide rigid. Match the user's requested visual count exactly (e.g. seven circles means seven).
- Keep labels close to the objects they describe; comparisons use common baselines, aligned columns and consistent colors. Increase size rather than squeezing text into leftover space. Delete ornamental text.
- Actively look for at least one meaningful real photograph, documented screenshot, or web-sourced image for a typical multi-slide lecture; use a visual that makes an abstract idea tangible or creates curiosity. Use image generation when a suitable real illustration is unavailable or when an original illustration is the requested result. Credit the original image and creator where known.

## 4. Write for someone who has not read the material

- Plain English, familiar verbs and concrete nouns. Explain an acronym in full at first use; introduce unfamiliar names and methods in a few clear words. Replace or explain awkward phrases rather than merely making them shorter. Read the wording as if you were a learner who has never encountered the topic: use “check the original policy” instead of “verify the governing source,” for example.
- Each slide needs one main message that passes the intellectual-value gate, expressed in the title or the visual. Use short sentences and labels; emphasize only the specific words that convey meaning. Avoid redundant headings, decorative numbering, overexplaining obvious points or making a slide into a transcript.
- Answer the student's likely next question: What happens? What is the difference? Why does this matter? What do I do? Do not repeat the obvious implication if the graphic already makes it clear.
- For numbers, state the unit, denominator or task, comparison group/date, and whether the figure is measured, illustrative, estimated, or reported by a company. When a study reports comparable results for multiple systems or conditions, show each named result in a labeled graph or table with a baseline where available; do not substitute an unexplained range or a giant isolated number. Use one representative measure when comparison would distract. Do not invent data.
- Read [references/evidence-and-examples.md](references/evidence-and-examples.md) for research, source, example, technical-accuracy and workshop guidance.

## 5. Edit and inspect

- Re-read the live slide immediately before editing; the user may be changing it at the same time. Handle concurrent changes carefully, using a revision guard or exact targeted edit when available. If a conflict persists, stop and report it rather than overwriting their work.
- For an ambiguous comment like "what does this mean?", answer plainly; if the context asks for a slide revision, also improve the wording. For "tease", remove the answer; for "just one study", select the best one; for "delete", remove the named element and its redundant caption.
- Preserve meaningful visual motifs and the number of stages, circles, diagrams, rows or columns the user explicitly asks for. Merge redundancy only when it preserves the conceptual sequence and all needed content.
- Before delivering, inspect the final rendered slides (in the final format, individually and together). Check large readability, hierarchy, balance, source-to-claim mapping, cropping, arrows, line wraps, legibility, slide numbers, and no overlap/clipping. Inspect the sequence as a whole: if most slides look like variants of text inside boxes, redesign the weakest layouts around pictures, graphs, or diagrams that actually explain the content. Fix and re-render. If visual inspection is unavailable, disclose that limit rather than assuming.
- Verify the edited deck saves and opens. Link the exact deck or relevant slide(s). Summarize what changed, note material assumptions or unverified elements, and do not write a long report on routine edits.
- If the user provided document/slide comments, respond to the relevant threads with the actual result where the platform supports it; do not resolve comments without permission. Do not silently modify the skill or unrelated files to learn from feedback; propose a reusable generalization when useful, or update when requested.

The skill applies to learning material, not to every presentation. A different explicit brief, design system or audience overrides its stylistic defaults.
