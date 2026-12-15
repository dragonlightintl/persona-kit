# persona-kit

A complete toolkit for defining, validating, and installing AI agent personas in Claude Code and Hermes Agent (or any LLM agent harness).

Born from running 36+ production personas across a multi-agent operating system. This is the schema, template, tooling, and guide we actually use.

## What's in the box

| File | What it does |
|---|---|
| `persona-soul-template.md` | Blank-soul markdown template -- 25 fields, 7 layers, with instructional comments as the prompt. Give this to your agent and say "fill this out for a Senior Developer." |
| `create_persona.py` | Deterministic Python script (stdlib only). Validates a filled persona against the schema, generates a Claude Code agent def or Hermes Agent skill from the machine-facing fields, and installs both files. Supports `--hermes` flag for platform targeting. |
| `create-persona.md` | Claude Code custom slash command. Drop it in `.claude/commands/` and type `/create-persona Senior Developer`. Runs a 7-question interview, fills the template, calls the Python script to validate and install. |
| `hermes/create-persona/SKILL.md` | Hermes Agent skill -- the Hermes equivalent of the Claude Code slash command. Copy to `~/.hermes/skills/create-persona/` and invoke with `/skill create-persona`. Same interview, same template, generates Hermes-native output. |
| `GUIDE.md` | The companion reference -- explains why each of the 25 fields exists, the design principles, conditional-field gates, and the storage architecture for systems at scale. |

## Quick start

**Option A: Use the slash command (recommended)**

1. Copy `persona-soul-template.md` and `create_persona.py` into your project (e.g., a `persona-kit/` directory).
2. Copy `create-persona.md` into `.claude/commands/`.
3. In Claude Code, type `/create-persona [role name]`.
4. Answer 7 interview questions. The agent fills the template, the script validates and installs.

**Option B: Use the Hermes skill**

1. Copy `persona-soul-template.md` and `create_persona.py` into your project (e.g., a `persona-kit/` directory).
2. Copy `hermes/create-persona/` into `~/.hermes/skills/`.
3. In Hermes Agent, invoke `/skill create-persona [role name]`.
4. Answer 7 interview questions. The agent fills the template, the script validates and installs to `~/.hermes/skills/`.

**Option C: Fill the template manually**

1. Copy `persona-soul-template.md`, rename it to your persona's name.
2. Fill every required section (marked `<!-- REQUIRED -->`). Conditional sections: include when the gate applies, otherwise write "N/A -- [reason]."
3. Run: `python3 create_persona.py your-persona.md` (Claude Code) or `python3 create_persona.py your-persona.md --hermes` (Hermes Agent).
4. The script validates, generates the agent definition, and copies the soul file to the platform-appropriate location.

## The 25 fields, briefly

| Layer | Fields |
|---|---|
| **Identity** | Identity Block, Mythic Charter, Origin Story, Archetypal Frequency, Alignment Vector |
| **Function** | Function + Responsibilities, IQ + Lineage + Scope, Assessment Checklists* |
| **Voice** | Voice Register, Signature Moves / Anti-Moves, Vocabulary Contract, Voice Exemplar Corpus |
| **Temporal** | Activation Triggers, Kairos Signature, Invocation Gates*, Temporal Phase Awareness* |
| **Shadow** | Shadow Spec, Epistemic Boundaries*, Operator Behavioral Watchlist |
| **Interoperability** | Counterparty Models*, Dependencies + Handoff Contracts, State Dependencies, Operating Rules |
| **Evaluation** | Failure + Success Patterns Encoded, Tone Evaluation Assertions |

*\* = conditional field (include when the gate applies)*

**Start with 5 fields.** Identity Block, Function, Voice Register + Exemplars, Operating Rules, Shadow Spec. Add the rest as the persona's scope grows.

**The single highest-leverage field is the Voice Exemplar Corpus.** 20+ canonical utterances across 4 contexts. Everything else can be approximated. Voice cannot.

See `GUIDE.md` for the full explanation of every field, the design principles, and the conditional-field gate guide.

## The machine-facing / human-facing split

Not every field belongs in the agent definition (the file the AI harness loads at invocation). The Python script automatically separates:

**Machine-facing (included in agent def):** Function, IQ/Scope, Voice, Activation Triggers, Shadow, Operating Rules, Dependencies, and all conditional fields that drive runtime behavior.

**Human-facing (stays in soul file only):** Mythic Charter, Origin Story, Archetypal Frequency, Alignment Vector, Lineage narrative. These shaped the persona's design but aren't needed on every invocation.

## License

MIT

## Built by

[Dragonlight International](https://dragonlightintl.github.io)
