# make-lectures (v0.4.0)

One reusable skill, `make-lecture-deck`, for creating and revising teaching presentations in Chaklam Silpasuwanchai's style. It is designed for university students, professionals and executives: plain English, varied visuals, research evidence, clear examples and practical activities. The lesson determines the layout, not the other way around.

## Install

### Codex

From a terminal (macOS/Linux), clone this repository and copy the **whole** skill folder into your user-level skills directory:

```bash
git clone https://github.com/chaklam-silpasuwanchai/make-lectures.git
mkdir -p ~/.agents/skills
cp -R make-lectures/plugins/teach/skills/make-lecture-deck ~/.agents/skills/
```

For a project-specific installation, use `.agents/skills/` within the project instead. If updating, replace the previous skill folder (including its references), not just SKILL.md. Start a new Codex session, then invoke `$make-lecture-deck` or describe a relevant task. See [OpenAI skill installation guidance](https://developers.openai.com/api/reference/cli).

### Claude Code

In Claude Code, add the marketplace and install the plugin:

```
/plugin marketplace add chaklam-silpasuwanchai/make-lectures
/plugin install teach@make-lectures
```

Alternatively copy the complete skill folder to `~/.claude/skills/` (user scope) or `.claude/skills/` (project scope). Invoke the installed skill, e.g. `/make-lecture-deck` for a manually installed skill, or ask Claude to make a lecture deck. Update or remove the old plugin/skill to avoid duplicate instructions.

### Claude web/desktop

Clone/download the repository, ZIP just the `make-lecture-deck/` folder (including its SKILL.md and references), then use Plugins → Add → Upload plugin, or Customize → Skills → Upload a skill if your UI uses the older name. Enable the skill. [Claude custom skills documentation](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

## Use

The skill chooses its mode automatically:

- **Existing deck:** review and suggest slide-specific improvements first. No live changes until you approve or request an edit.
- **No existing deck:** create a new lecture from scratch, including research, narrative, visuals and activities where appropriate.
- **Explicit edit or approval:** update the existing deck in place.

The skill also applies an intellectual-value gate: a slide should teach something meaningful, not just state the obvious. Credible research can justify a familiar point when it gives a useful magnitude, mechanism or practical consequence.

- "Use make-lecture-deck to build a two-hour lecture on AI agents for business executives, with a hands-on activity."
- "Read my existing Google Slides and improve the flow, simplify the wording, and make the diagrams more visual."
- "Revise only this slide. Keep the seven circles, add one meaningful example below each, and use plain English."
- "Find one convincing study with a graph, cite each result, and add a short provocative interlude."

The assistant needs appropriate presentation-editing tools to build or edit slide files, and access to web search for current facts and image sources. Installation does not grant these permissions or install connectors.

## What this skill teaches

- Visual variety: plan distinct compositions and meaningful images, circles, graphs, tables, diagrams, source-backed quotes and memorable memes; avoid repetitive text boxes and card grids.
- Tease a concept before giving the answer; use a concrete worked example to explain it, and evidence to prove the point.
- Preserve requested structure and visual motifs; keep slide text large, spare and readable.
- Cite numerical claims and images precisely; prefer labeled comparisons over unexplained ranges, and separate confirmed facts from illustrative examples.
- Edit the live deck carefully, render/inspect changes, and finish with something learners can use.

## Repository layout

```
plugins/teach/skills/make-lecture-deck/
  SKILL.md
  references/
    visual-language.md
    evidence-and-examples.md
```

The Claude plugin packages the same single skill. No separate workshop-document skill is included.

## Test the teaching skill

[Forward test and scoring rubric](tests/forward-test.md) — create a fresh 8-slide lecture and assess its actual visual teaching behavior, evidence, readability and activity. This is different from structural validation.

## Validate

```bash
python3 scripts/validate.py
```

This checks the single skill, frontmatter, linked references, and matching release metadata. The skill itself has no Python or JavaScript dependencies.
