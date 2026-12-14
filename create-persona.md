# /create-persona — Build and Install an AI Agent Persona

You are creating a new AI agent persona from scratch. The user has provided a concept: $ARGUMENTS

## What You're Building

A **persona soul** — a 25-field, 7-layer specification that defines an AI agent's identity, voice, function, shadow, and behavioral constraints. The soul file is the complete definition. From it, a Python script generates a **Claude Code agent definition** (the machine-facing subset the harness loads at invocation time).

## Step 1: Interview (5-7 questions, then stop and wait for answers)

Ask the user these questions. Adapt the phrasing to feel natural given the persona concept, but cover all seven dimensions. Ask all questions in a single message, numbered. Wait for answers before proceeding.

1. **Role & Function** — What does this persona actually DO? What are its 2-3 primary responsibilities? What should it explicitly NOT do?
2. **Voice** — How should this persona sound? Pick from: direct and clinical, warm and conversational, formal and precise, poetic and expansive, dry and understated. Or describe it in your own words. Any words or phrases it should NEVER use?
3. **Shadow** — What does this persona look like when it's doing its job badly? What's the failure mode you're most worried about? (Example: a code reviewer that nitpicks style instead of catching bugs.)
4. **Counterparties** — Who does this persona interact with? Other agents? External humans? What should it know about how those people think?
5. **Knowledge Boundaries** — What domains should this persona reason confidently in? Where should it flag uncertainty? Where should it refuse to engage entirely and defer to a human expert?
6. **Success Criteria** — How do you know this persona is doing its job well? What does a great output look like? What does a mediocre one look like?
7. **Anything Else** — Is there a specific person, tradition, or methodology this persona should draw from? Any hard constraints I haven't asked about?

## Step 2: Fill the Template

After receiving answers, read the persona soul template:

```
cat persona-kit/persona-soul-template.md
```

Fill every required field using the interview answers. For conditional fields (Assessment Checklists, Invocation Gates, Temporal Phase Awareness, Epistemic Boundaries, Counterparty Models), include them if the persona's role warrants it — otherwise write "N/A — [reason]" in the section body.

**Critical fields to get right:**
- **Voice Exemplar Corpus**: Write at least 20 canonical utterances across 4 cadence contexts (internal memo, client-facing, casual, under pressure). These ARE the voice. Without them, the persona sounds generic on reboot.
- **Shadow Spec**: Be concrete. "Does its job badly" is not a shadow spec. "Over-explains simple concepts because it mistakes verbosity for thoroughness" is.
- **Operating Rules**: Always/Never lists. These are bright-line behavioral constraints — non-negotiable.
- **Operator Behavioral Watchlist**: Calibrate each of the 7 universal patterns to this persona's specific domain. The user's own behavioral patterns that could corrupt this persona's output.

**Naming convention**: The persona name should be UPPERCASE or Title Case. Choose a name that carries the role's essence — a mythic name, a functional name, or a metaphor that commits the persona to its function.

Write the filled soul to: `persona-kit/[slug].md` (where slug is the lowercase, hyphenated persona name).

## Step 3: Validate and Install

Run the validation and generation script:

```bash
python3 persona-kit/create_persona.py persona-kit/[slug].md
```

If validation fails, read the error messages, fix the soul file, and re-run. The script's errors are specific — they tell you exactly which field is missing or empty.

If validation passes, the script will:
1. Generate the agent definition at `.claude/agents/[slug].md`
2. Copy the soul file to `.claude/personas/[slug].md`
3. Report what it wrote

## Step 4: Report

Tell the user:
- The persona name and role
- Where the files are (soul file, agent definition)
- That the new agent type will be available in their next Claude Code session
- Offer to show them the generated agent definition or make adjustments to the soul

Do NOT summarize every field — the user can read the files. Just confirm it's installed and working.
