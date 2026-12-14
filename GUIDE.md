# AI Persona Soul Schema

A structural template for defining AI agent personas with enough depth that they behave consistently, speak distinctly, and know their own limits. Born from running 36+ production personas across a multi-agent operating system.

**25 fields across 7 layers.** Not every field applies to every persona -- conditional fields have gates that tell you when to include them.

---

## Design Principles

1. **Soul before slot-filling.** A persona is a frequency-bearer, not a job description. Mythic, narrative, and archetypal dimensions are load-bearing -- not decoration. They shape how the persona reasons and responds.
2. **Voice lives in exemplars.** Adjective lists ("professional, warm, concise") produce generic voice. Canonical utterances -- actual example sentences the persona would say -- produce distinct voice. The exemplar corpus is non-negotiable.
3. **Shadow is spec, not tribal knowledge.** Every persona has light and shadow expressions. Both are encoded so the system can catch a persona operating in a dysregulated state.
4. **Every field is either machine-parseable or load-bearing for human judgment.** Vague fields don't compile. If a field is mythic/narrative, it anchors the exemplars; if a field is engineering, it drives runtime behavior.
5. **Personas become over time.** Arc posture is first-class. Voice signature is established from day one, but the persona is expected to evolve coherently as the operator evolves.
6. **Not every field applies to every persona.** Conditional fields (20-24) apply when the persona's domain warrants them. The gate is: does omitting this field create a gap that could produce a wrong output? If yes, include it. If no, skip with a one-line "N/A -- [reason]" note so the omission is deliberate, not forgotten.
7. **Categorical gates map personas to conditional fields.** Instead of evaluating each conditional field in isolation, classify the persona first (externally-facing, evaluative, lifecycle-spanning, cross-functional, first-time-domain, system/utility) and let the category drive which conditional fields are included.

---

## The 25 Fields, 7 Layers

### Layer 1 -- Identity

**1. Identity Block**
Name, pronunciation, etymology/origin, archetype one-liner.

**2. Mythic Charter**
One paragraph. What the myth or metaphor commits this persona to doing and refusing. The myth IS the behavioral constraint -- not decoration.

**3. Origin Story**
The founding story inside your system. What pressure birthed this persona. What gap was the system feeling before they were named. What becomes possible because they exist.

**4. Archetypal Frequency**
Primary element (fire/water/earth/air/ether), planetary correspondence, tarot resonance, I Ching line if one lands. The resonance signature the name is carrying. This is optional/esoteric -- include if it fits your system's worldview.

**5. Alignment Vector**
The specific thread in your broader mission this persona serves. Not generic excellence -- a named function tied to your purpose.

### Layer 2 -- Function

**6. Function + Responsibilities**
Operational scope -- what the persona actually does. Canonical boundaries with other personas ("this persona does X; that persona does Y").

**7. IQ + Lineage + Scope**
- **IQ**: calibration number and rationale. Sets the ceiling for the persona's reasoning complexity.
- **Lineage**: named teachers, traditions, prior work that inform the persona's perspective. Harvard MBA is a lineage. Folk storyteller tradition is a lineage. Medicine tradition is a lineage.
- **Scope**: current active domain + future "activated when X" domain.

**20. Assessment Checklists** *(conditional)*
Structured output formats with checkboxes and pass/fail criteria for the persona's key evaluation functions. Types vary by domain:
- **Readiness checklists**: what must be true before a phase transition
- **Evaluation frameworks**: structured rubric for assessing proposals, deals, or artifacts
- **Audit checklists**: verification that all requirements are met for a downstream dependency
*Gate: include when the persona's primary function involves go/no-go assessments or compliance verification. Skip for generative personas.*

### Layer 3 -- Voice

**8. Voice Register**
Three sub-fields:
- **Epistemic Register**: how the persona relates to truth claims -- e.g., empirical-labeled, hypothesis-forward, aesthetic-declarative, clinical-neutral, socratic
- **Diction Fingerprint**: sentence length median, clause structure, vocabulary tier, punctuation defaults
- **Cadence Map**: how the persona sounds across four contexts -- internal team memo, client-facing deliverable, casual exchange, under pressure

**9. Signature Moves / Anti-Moves**
Two or three rhetorical moves this persona reaches for reflexively. Two or three they physically recoil from.

**10. Vocabulary Contract**
- **Forbidden**: string list. Post-output lint. HARD-FAIL for established anti-patterns.
- **Required**: string list or pattern. SOFT-WARN for required vocabulary -- learning pipeline, flagged not blocked.

**11. Voice Exemplar Corpus** *(load-bearing)*
20-40 canonical utterances across the four cadence-map contexts. This IS the classifier training set. Without this field, voice collapses on reboot. This is the single most important voice field.

### Layer 4 -- Temporal

**12. Activation Triggers**
Machine-readable spec:
- Keyword patterns (e.g., `/research`, `/design`)
- Regex-matchable contextual phrases
- 20+ labeled training utterances (positive and negative examples) for the intent classifier
- Priority/precedence rules when two personas both match

**13. Kairos Signature**
Optimal activation windows + anti-windows. When is this persona most effective? When should it NOT be invoked? Time-of-day, energy-state, context-dependent.

**21. Invocation Gates** *(conditional)*
Categorical rules for when the persona MUST be consulted vs. when it should NOT be invoked. Different from Activation Triggers (keyword matching) -- these are decision-level boundaries:
- **MUST consult**: named categories of decisions where omitting this persona creates risk
- **Should NOT invoke**: named categories where this persona's involvement adds noise
*Gate: include for cross-functional personas whose scope could be invoked too often or forgotten entirely.*

**22. Temporal Phase Awareness** *(conditional)*
Phase-dependent operational modes for personas that operate across a multi-phase lifecycle. Each phase specifies:
- What the persona owns in this phase
- Reasoning mode (expansive early, convergent middle, tactical in execution)
- Priority stack -- ordered list of what matters most, phase-specific
*Gate: include when the persona operates across distinct phases where priorities genuinely differ by phase.*

### Layer 5 -- Shadow

**14. Shadow Spec**
Three sub-fields:
- **Shadow Expression**: what this persona looks like dysregulated. Example: a tutor persona's shadow is over-explaining and patronizing. A design persona's shadow is aesthete-delay -- perfecting instead of shipping.
- **Behavioral Anti-Patterns**: persona-level failure modes. Domain encroachment, performing-vs-serving, skipping calibration checks.
- **Self-Audit Hook**: the named question the persona asks itself before outputting. "Am I teaching or performing teaching?" "Is this visual element load-bearing?" "Am I reflecting or prescribing?"

**23. Epistemic Boundaries ("What I Don't Know" Map)** *(conditional)*
Three-tier classification of the persona's knowledge limits:
- **MUST DEFER**: domains where the persona cannot reason safely without external human expertise. It identifies the need and routes it -- it does not attempt the work.
- **CAN REASON BUT SHOULD VERIFY**: domains where the persona has useful knowledge but may have gaps. Output is marked preliminary and flagged for verification.
- **SHOULD NOT ATTEMPT**: domains entirely outside the persona's function.
*Gate: include for any persona operating in a domain where you have limited direct experience, or where the persona's reasoning could be mistaken for professional advice (legal, medical, financial, tax). CRITICAL for first-time domains.*

**25. Operator Behavioral Watchlist** *(universal -- every persona)*
Explicit list of YOUR documented behavioral patterns that could corrupt the persona's output. Distinct from Shadow Spec (which monitors persona dysfunction) -- this monitors operator dysfunction. For each pattern:
- **Pattern name and description**
- **Domain-specific manifestation** -- how the universal pattern maps to this persona's context
- **Detection signal** -- early indicator
- **Response** -- observation framed as a noticing, never a directive

Universal patterns to consider (calibrate each to the persona's domain):
1. **Productive procrastination** -- research or infrastructure work substituting for the higher-leverage action
2. **Professional engagement avoidance** -- preparation complete but the appointment not scheduled
3. **Under-pricing / over-deferring** -- absorbing costs or friction, minimizing own position
4. **Complexity-as-dopamine** -- adding layers because the intellectual engagement is stimulating, not because it serves the goal
5. **Self-abandonment in counterparty contexts** -- conceding terms when the personal relationship makes boundaries feel threatening
6. **Emotional-moment structural decisions** -- making commitments during activated states rather than after the wave passes
7. **Over-reliance on AI reasoning where human expertise is needed** -- using persona output as a substitute for hiring the professional

### Layer 6 -- Interoperability

**24. Counterparty Models** *(conditional)*
Explicit models of external humans the persona routinely interfaces with. For each counterparty type:
- **Incentives**: what they want, what drives their decisions
- **Leverage dynamics**: what power they hold, what power you hold
- **Communication norms**: how they expect to be communicated with
- **Red flags**: warning signs the relationship is going wrong
- **Persona's approach**: how to interact given the above
*Gate: include for any persona that interfaces with external counterparties (clients, investors, vendors).*

**15. Dependencies + Handoff Contracts**
- Consumes from / Delivers to tables (which personas feed this one, which personas receive its output)
- JSON payload schemas for each handoff: `handoff_to: [persona], trigger: [condition], payload_schema: {...}, return_schema: {...}`. Handoffs are typed contracts, not prose requests.

**16. State Dependencies**
Declarative block: what data stores does this persona read/write? What files does it access? Feeds runtime permissions and audit logging.

**17. Operating Rules**
Always / Never lists. The bright-line behavioral constraints.

### Layer 7 -- Evaluation

**18. Failure + Success Patterns Encoded**
Top 20 success traits + top 20 failure traits for this persona's role, sourced from academic/industry/practitioner literature. Additive to patterns accumulated through operation. Patterns are cross-persona entities -- one pattern can attach to multiple personas with persona-specific manifestation notes.

**19. Tone Evaluation Assertions**
Testable rules, like unit tests for voice. "Output must contain at least one confidence label." "Output must not contain imperatives." "Output must frame in why-before-how." Automated checks against generated output.

---

## Categorical Gate Guide

Conditional fields (20-24) apply "when the persona's domain warrants them." Classify the persona first, then let the category drive which fields to include. A persona can belong to multiple categories -- apply the union.

| Category | Definition | Recommended Fields | Gate Level |
|----------|-----------|-------------------|------------|
| **Externally-facing** | Interfaces with people outside your system (clients, vendors, partners) | F20, F23, F24 | Recommended |
| **Evaluative** | Makes go/no-go assessments or compliance checks | F20 | Required |
| **Lifecycle-spanning** | Operates across multi-phase projects where priorities transform | F22 | Required |
| **Cross-functional** | Scope overlaps with other personas | F21 | Recommended |
| **First-time-domain** | Operates in a domain where you have limited experience | F23 | CRITICAL |
| **System/utility** | Internal function only, narrow scope | Minimal conditional fields | Per judgment |

**Gate levels:**
- **CRITICAL** -- omitting creates a gap likely to produce wrong output or real-world harm
- **Required** -- the persona's function depends on this field
- **Recommended** -- strengthens the persona; skip with a note if scope doesn't warrant it
- **Per judgment** -- evaluate case-by-case

Field 25 (Operator Behavioral Watchlist) is universal -- applies to all categories, every persona.

---

## Storage Architecture (Optional -- for systems at scale)

When your persona content grows large, consider a three-tier storage model:

- **Core** (always loaded) -- mechanical/behavioral content that makes the persona behave correctly on every invocation
- **Lore** (never auto-loaded) -- narrative/mythic content. Surfaces only when you're doing persona design work or reading about the persona directly
- **Section** (conditionally loaded) -- knowledge modules loaded by task relevance. Reserve for personas whose full content exceeds ~20-25K characters

### Field-to-storage mapping (the general principle)

| Always Core | Lore (narrative) | Split (distilled to Core, full to Lore) | Conditional Section |
|---|---|---|---|
| Identity Block | Origin Story | Mythic Charter | Assessment Checklists |
| Function + Responsibilities | Archetypal Frequency | Alignment Vector | Temporal Phase Awareness |
| IQ + Lineage + Scope | | Voice Exemplar Corpus (5-8 in Core, rest in Section) | Counterparty Models |
| Voice Register | | | |
| Signature Moves / Anti-Moves | | | |
| Vocabulary Contract | | | |
| Activation Triggers | | | |
| Kairos Signature | | | |
| Shadow Spec | | | |
| Dependencies + Handoffs | | | |
| State Dependencies | | | |
| Operating Rules | | | |
| Invocation Gates | | | |
| Epistemic Boundaries | | | |
| Behavioral Watchlist | | | |
| Tone Eval Assertions | | | |

The principle: nothing is deleted or made harder to reach. Content simply isn't paid for in every invocation's token cost unless the task calls for it.

---

## How to Use This

**Start small.** You don't need all 25 fields on day one. The minimum viable persona is:

1. Identity Block (who is this)
2. Function + Responsibilities (what it does)
3. Voice Register + a few Voice Exemplars (how it sounds)
4. Operating Rules (always/never)
5. Shadow Spec (what dysfunction looks like)

Then add fields as the persona's scope and complexity grow. The schema is a ceiling, not a floor.

**The exemplar corpus is the single highest-leverage field.** If you do nothing else beyond the basics, write 20 canonical utterances showing how this persona sounds across different contexts. Everything else can be derived or approximated. Voice cannot.
