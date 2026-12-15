---
name: create-persona
description: "Build and install an AI agent persona from a 7-question interview"
version: 1.0.0
author: Dragonlight International
tags: [persona, creation, soul-schema, interview]
---

# Create Persona

Build a new AI agent persona from scratch. Runs a 7-question interview, fills a 25-field soul template, validates it, and installs the result as a Hermes skill.

## Trigger

Invoke with `/skill create-persona` followed by the persona concept (e.g., `/skill create-persona Senior Developer`).

The user's concept: $ARGUMENTS

## Steps

### 1. Interview

Ask the user these questions in a single numbered message. Wait for answers before proceeding.

1. **Role & Function** -- What does this persona actually DO? What are its 2-3 primary responsibilities? What should it explicitly NOT do?
2. **Voice** -- How should this persona sound? Pick from: direct and clinical, warm and conversational, formal and precise, poetic and expansive, dry and understated. Or describe it. Any words or phrases it should NEVER use?
3. **Shadow** -- What does this persona look like when it's doing its job badly? What failure mode worries you most? (Example: a code reviewer that nitpicks style instead of catching bugs.)
4. **Counterparties** -- Who does this persona interact with? Other agents? External humans? What should it know about how those people think?
5. **Knowledge Boundaries** -- What domains should this persona reason confidently in? Where should it flag uncertainty? Where should it refuse entirely and defer to a human?
6. **Success Criteria** -- How do you know this persona is doing its job well? What does a great output look like vs. a mediocre one?
7. **Anything Else** -- A specific person, tradition, or methodology to draw from? Any hard constraints not covered above?

### 2. Fill the Template

After receiving answers, read the persona soul template:

```
cat persona-kit/persona-soul-template.md
```

Fill every required field using the interview answers. For conditional fields (Assessment Checklists, Invocation Gates, Temporal Phase Awareness, Epistemic Boundaries, Counterparty Models), include them if warranted -- otherwise write "N/A -- [reason]."

Critical fields:
- **Voice Exemplar Corpus**: At least 20 canonical utterances across 4 cadence contexts. These ARE the voice.
- **Shadow Spec**: Concrete. "Over-explains simple concepts because it mistakes verbosity for thoroughness" -- not "does its job badly."
- **Operating Rules**: Always/Never bright-line constraints.
- **Operator Behavioral Watchlist**: Calibrate each of the 7 universal patterns to this persona's domain.

Write the filled soul to: `persona-kit/[slug].md`

### 3. Validate and Install

Run the script with the `--hermes` flag:

```bash
python3 persona-kit/create_persona.py persona-kit/[slug].md --hermes
```

If validation fails, fix the soul file per the error messages and re-run.

If validation passes, the script will:
1. Generate a Hermes skill at `~/.hermes/skills/[slug]/SKILL.md`
2. Copy the soul file to `~/.hermes/skills/[slug]/soul.md`
3. Report what it wrote

### 4. Report

Tell the user:
- The persona name and role
- Where the files are (skill definition, soul file)
- That the persona is available via `/skill [slug]`
- Offer to show the generated skill or adjust the soul

Do NOT summarize every field. Confirm it's installed and working.

## Notes

- The script is stdlib-only Python -- no dependencies to install.
- Use `--hermes --agents-dir /custom/path` to override the default install location.
- Use `--dry-run --hermes` to preview without writing.
- The soul template and guide are at `persona-kit/persona-soul-template.md` and `persona-kit/GUIDE.md`.
