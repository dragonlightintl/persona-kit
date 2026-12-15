#!/usr/bin/env python3
"""
create_persona.py — Validate a filled persona soul and generate an agent
definition for Claude Code or Hermes Agent.

Deterministic operations only. No AI, no network, no database — stdlib only.

USAGE
    python3 create_persona.py <filled-soul.md>                # validate + generate (Claude Code)
    python3 create_persona.py <filled-soul.md> --hermes        # generate for Hermes Agent
    python3 create_persona.py <filled-soul.md> --validate      # validate only
    python3 create_persona.py <filled-soul.md> --dry-run       # print agent def, don't write
    python3 create_persona.py <filled-soul.md> --agents-dir /path/to/output

THE MACHINE-FACING / HUMAN-FACING SPLIT
    A persona soul has 25 fields across 7 layers. Not all of them belong in an
    agent definition (the file the AI harness reads at invocation time).

    Machine-facing (included in agent def):
      Function, IQ/Scope, Voice, Activation Triggers, Kairos, Shadow,
      Epistemic Boundaries, Operating Rules, Dependencies, State Dependencies,
      Assessment Checklists, Invocation Gates, Temporal Phase Awareness,
      Counterparty Models, Failure/Success Patterns, Tone Assertions,
      Operator Behavioral Watchlist

    Human-facing (stays in the soul file, excluded from agent def):
      Mythic Charter, Origin Story, Archetypal Frequency, Alignment Vector,
      Lineage (the narrative portion — IQ number and Scope are kept)

    The split is: does the AI need this at runtime to behave correctly?
    If yes -> agent def. If it shaped the persona's design but isn't needed
    on every invocation -> soul file only.

PLATFORM TARGETS
    --hermes    Generate a Hermes Agent skill at ~/.hermes/skills/<slug>/SKILL.md
                instead of a Claude Code agent at .claude/agents/<slug>.md.
                The --agents-dir flag overrides the Hermes default path.
"""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

# ---------------------------------------------------------------------------
# Schema: required headings and their classification
# ---------------------------------------------------------------------------

REQUIRED_HEADINGS = [
    "mythic charter",
    "origin story",
    "alignment vector",
    "function + responsibilities",
    "iq + lineage + scope",
    "voice register",
    "signature moves / anti-moves",
    "vocabulary contract",
    "voice exemplar corpus",
    "activation triggers",
    "kairos signature",
    "shadow spec",
    "operator behavioral watchlist",
    "dependencies + handoff contracts",
    "state dependencies",
    "operating rules",
    "failure + success patterns encoded",
    "tone evaluation assertions",
]

CONDITIONAL_HEADINGS = [
    "assessment checklists",
    "invocation gates",
    "temporal phase awareness",
    "epistemic boundaries",
    "counterparty models",
]

ALL_KNOWN_HEADINGS = REQUIRED_HEADINGS + CONDITIONAL_HEADINGS + [
    "archetypal frequency",
]

# Human-facing sections: excluded from agent definition
HUMAN_FACING_KEYWORDS = [
    "mythic charter",
    "origin story",
    "archetypal frequency",
    "alignment vector",
    "lineage",
]

# Machine-facing sections: included in agent definition, bucketed for ordering
BUCKET_MAP = [
    ("function + responsibilit", "function"),
    ("iq + lineage + scope", "function"),
    ("scope", "function"),
    ("does not own", "function"),
    ("assessment checklist", "assessment"),
    ("quality gate", "assessment"),
    ("evaluation framework", "assessment"),
    ("readiness checklist", "assessment"),
    ("voice register", "voice"),
    ("voice exemplar", "voice"),
    ("signature moves", "voice"),
    ("vocabulary contract", "voice"),
    ("diction", "voice"),
    ("cadence map", "voice"),
    ("epistemic register", "voice"),
    ("activation trigger", "invocation"),
    ("invocation gate", "invocation"),
    ("must consult", "invocation"),
    ("should not invoke", "invocation"),
    ("kairos signature", "kairos"),
    ("shadow spec", "shadow"),
    ("shadow expression", "shadow"),
    ("behavioral anti-pattern", "shadow"),
    ("self-audit hook", "shadow"),
    ("operator behavioral watchlist", "shadow"),
    ("epistemic boundaries", "epistemic"),
    ("what i don't know", "epistemic"),
    ("must defer", "epistemic"),
    ("should not attempt", "epistemic"),
    ("temporal phase awareness", "temporal_phase"),
    ("counterparty model", "counterparty"),
    ("dependencies + handoff", "dependencies"),
    ("dependencies & handoff", "dependencies"),
    ("consumes from", "dependencies"),
    ("delivers to", "dependencies"),
    ("state dependenc", "state_deps"),
    ("operating rules", "operating_rules"),
    ("operating protocol", "operating_rules"),
    ("failure + success pattern", "patterns"),
    ("failure pattern", "patterns"),
    ("success pattern", "patterns"),
    ("tone evaluation assertion", "tone_assertions"),
]

BUCKET_DISPLAY_ORDER = [
    ("function", "Function, Responsibilities & Scope"),
    ("invocation", "Invocation Gates & Activation Boundaries"),
    ("voice", "Voice Register & Output Contract"),
    ("operating_rules", "Operating Rules"),
    ("shadow", "Shadow Spec & Behavioral Watchlist"),
    ("epistemic", "Epistemic Boundaries"),
    ("temporal_phase", "Temporal Phase Awareness"),
    ("counterparty", "Counterparty Models"),
    ("assessment", "Assessment Checklists"),
    ("dependencies", "Dependencies & Handoff Contracts"),
    ("state_deps", "State Dependencies"),
    ("patterns", "Failure & Success Patterns"),
    ("tone_assertions", "Tone Evaluation Assertions"),
    ("kairos", "Kairos Signature"),
]

# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
H2_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
HEADER_RE = re.compile(r"^(#{2,3})\s+(.+?)\s*$", re.MULTILINE)
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
PLACEHOLDER_RE = re.compile(r"^\[.+\]\s*$", re.MULTILINE)
META_RE = re.compile(
    r"^>\s*\*{0,2}([A-Za-z][A-Za-z \-/]*?)\*{0,2}:\s*(.+?)\s*$", re.MULTILINE
)


def slugify(name: str) -> str:
    norm = unicodedata.normalize("NFKD", name)
    ascii_name = norm.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", ascii_name).strip("-")


def strip_comments(text: str) -> str:
    return COMMENT_RE.sub("", text)


def parse_h1(text: str):
    m = H1_RE.search(text)
    if not m:
        return None, None
    full = m.group(1).strip()
    parts = re.split(r"\s+[—–-]+\s+", full, maxsplit=1)
    name = parts[0].strip()
    role = parts[1].strip() if len(parts) > 1 else None
    return name, role


def parse_meta(text: str) -> dict:
    meta = {}
    for m in META_RE.finditer(text):
        key = m.group(1).strip().lower().strip("*").strip()
        val = m.group(2).strip().lstrip("*").strip()
        if key and val:
            meta[key] = val
    return meta


def parse_sections(text: str):
    """Split on H2 boundaries. Returns list of {title, body, body_stripped}."""
    matches = list(H2_RE.finditer(text))
    sections = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        raw_body = text[m.end():end].strip()
        stripped = strip_comments(raw_body).strip()
        stripped = PLACEHOLDER_RE.sub("", stripped).strip()
        # Remove horizontal rules
        stripped = re.sub(r"^\s*-{3,}\s*$", "", stripped, flags=re.MULTILINE).strip()
        sections.append({
            "title": m.group(1).strip(),
            "body": raw_body,
            "body_stripped": stripped,
        })
    return sections


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

class ValidationResult:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.info = []

    @property
    def passed(self):
        return len(self.errors) == 0

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def report(self):
        lines = []
        if self.errors:
            lines.append(f"\n  ERRORS ({len(self.errors)}):")
            for e in self.errors:
                lines.append(f"    ✗ {e}")
        if self.warnings:
            lines.append(f"\n  WARNINGS ({len(self.warnings)}):")
            for w in self.warnings:
                lines.append(f"    ⚠ {w}")
        if self.info:
            lines.append(f"\n  INFO:")
            for i in self.info:
                lines.append(f"    · {i}")
        if self.passed:
            lines.insert(0, "  VALIDATION PASSED")
        else:
            lines.insert(0, "  VALIDATION FAILED")
        return "\n".join(lines)


def validate(text: str) -> ValidationResult:
    result = ValidationResult()

    # Check H1 (persona name + role)
    name, role = parse_h1(text)
    if not name or name.startswith("["):
        result.error("Missing persona name in H1 (# [NAME] — [Role Title])")
    elif name == name.lower():
        result.warn(f"Persona name '{name}' is lowercase — convention is UPPERCASE or Title Case")
    if not role or role.startswith("["):
        result.error("Missing role title in H1 (# NAME — [Role Title])")

    # Parse sections
    sections = parse_sections(text)
    found_titles = [s["title"].lower() for s in sections]

    # Check required headings
    for req in REQUIRED_HEADINGS:
        matches = [t for t in found_titles if req in t.lower()]
        if not matches:
            result.error(f"Missing required section: '{req}'")

    # Check for empty required sections
    for sec in sections:
        title_lower = sec["title"].lower()
        is_required = any(req in title_lower for req in REQUIRED_HEADINGS)
        if is_required and not sec["body_stripped"]:
            result.error(f"Required section '{sec['title']}' is empty (still has placeholders only)")

    # Check for unfilled placeholders in required sections
    for sec in sections:
        title_lower = sec["title"].lower()
        is_required = any(req in title_lower for req in REQUIRED_HEADINGS)
        if is_required:
            placeholder_count = len(PLACEHOLDER_RE.findall(sec["body"]))
            real_content = sec["body_stripped"]
            if placeholder_count > 0 and len(real_content) < 50:
                result.error(
                    f"Section '{sec['title']}' appears to still have unfilled "
                    f"placeholders ({placeholder_count} found) with minimal real content"
                )

    # Check conditional sections — warn if present but empty
    for cond in CONDITIONAL_HEADINGS:
        matches = [s for s in sections if cond in s["title"].lower()]
        for s in matches:
            if not s["body_stripped"]:
                result.warn(
                    f"Conditional section '{s['title']}' is present but empty — "
                    f"either fill it or replace with 'N/A — [reason]'"
                )

    # Voice exemplar count check
    for sec in sections:
        if "voice exemplar" in sec["title"].lower():
            numbered = re.findall(r"^\s*\d+\.", sec["body"], re.MULTILINE)
            if len(numbered) < 10:
                result.warn(
                    f"Voice Exemplar Corpus has {len(numbered)} numbered entries — "
                    f"minimum 20 recommended for reliable voice (found in '{sec['title']}')"
                )
            elif len(numbered) >= 20:
                result.info.append(
                    f"Voice Exemplar Corpus: {len(numbered)} entries (good coverage)"
                )

    # Check for N/A conditional sections (valid — just note them)
    for sec in sections:
        if "n/a" in sec["body_stripped"].lower()[:20]:
            result.info.append(f"Section '{sec['title']}' marked N/A (acknowledged)")

    return result


# ---------------------------------------------------------------------------
# Agent definition generation
# ---------------------------------------------------------------------------

def is_human_facing(title: str) -> bool:
    t = title.lower()
    # Strip parenthetical qualifiers
    t_bare = re.sub(r"\(.*?\)", "", t).strip()
    # Special case: "IQ + Lineage + Scope" is NOT fully human-facing —
    # the Lineage subsection is stripped separately, IQ and Scope are kept
    if "iq" in t and "lineage" in t and "scope" in t:
        return False
    for kw in HUMAN_FACING_KEYWORDS:
        if kw in t or kw in t_bare:
            return True
    return False


def classify_to_bucket(title: str):
    t = title.lower()
    t_bare = re.sub(r"\(.*?\)", "", t).strip()
    for kw, bucket in BUCKET_MAP:
        if kw in t or kw in t_bare:
            return bucket
    return None


def strip_lineage_subsection(body: str) -> str:
    """Remove ### Lineage subsection from IQ + Lineage + Scope —
    lineage is human-facing narrative; IQ number and Scope are kept."""
    headers = list(HEADER_RE.finditer(body))
    drop_start = None
    drop_end = None
    for i, h in enumerate(headers):
        if "lineage" in h.group(2).lower():
            drop_start = h.start()
            # Find next header at same or higher level
            level = len(h.group(1))
            for nxt in headers[i + 1:]:
                if len(nxt.group(1)) <= level:
                    drop_end = nxt.start()
                    break
            if drop_end is None:
                drop_end = len(body)
            break
    if drop_start is not None:
        body = body[:drop_start] + body[drop_end:]
    return body.strip()


def strip_narrative_footer(body: str) -> str:
    """Remove trailing italic narrative footers (naming/locking provenance)."""
    parts = re.split(r"\n\s*\n", body)
    if not parts:
        return body
    last = parts[-1].strip()
    if re.match(r"^\*(?!\*)(?:named|created|locked)\b", last, re.IGNORECASE):
        parts = parts[:-1]
    return "\n\n".join(p for p in parts if p.strip()).strip()


def trim_exemplars(title: str, body: str, max_per_context: int = 2, max_total: int = 10) -> str:
    """Trim voice exemplar corpus to a grounding subset for the agent def."""
    if "exemplar" not in title.lower():
        return body
    sub_headers = list(re.finditer(r"^###\s+(.+?)\s*$", body, re.MULTILINE))
    if not sub_headers:
        lines = [l for l in body.splitlines() if re.match(r"^\s*\d+\.", l)]
        if len(lines) <= max_total:
            return body
        return "\n".join(lines[:max_total]) + \
            f"\n\n*(trimmed to {max_total}-exemplar grounding subset; full corpus in soul file)*"
    out_parts = []
    total = 0
    for i, h in enumerate(sub_headers):
        end = sub_headers[i + 1].start() if i + 1 < len(sub_headers) else len(body)
        sub_body = body[h.end():end]
        numbered = [l for l in sub_body.splitlines() if re.match(r"^\s*\d+\.", l.strip())]
        keep = numbered[:max_per_context]
        if not keep:
            continue
        out_parts.append(f"### {h.group(1)}\n" + "\n".join(keep))
        total += len(keep)
        if total >= max_total:
            break
    if not out_parts:
        return body
    return "\n\n".join(out_parts) + \
        "\n\n*(trimmed to grounding subset spanning cadence contexts; full corpus in soul file)*"


def generate_agent_def(text: str, persona_name: str, role: str, meta: dict) -> str:
    slug = slugify(persona_name)
    description = role if role else f"{persona_name} persona agent"

    # Build frontmatter
    fm_lines = ["---", f"name: {slug}", f"description: {description}", "---"]
    frontmatter = "\n".join(fm_lines)

    # Header comment
    header = (
        f"<!--\n"
        f"GENERATED FILE — DO NOT EDIT BY HAND.\n"
        f"Source soul: {slug}.md\n"
        f"Generated by: python3 create_persona.py\n"
        f"Regenerate after editing the soul: re-run the command above.\n"
        f"Machine-facing extraction only — mythology, origin narrative,\n"
        f"archetypal correspondences, and lineage narrative stay in the\n"
        f"soul file; they are intentionally absent here.\n"
        f"-->\n"
    )

    # Classify sections into buckets
    sections = parse_sections(text)
    buckets = {b: [] for b, _ in BUCKET_DISPLAY_ORDER}

    for sec in sections:
        clean_body = strip_comments(sec["body"]).strip()
        clean_body = strip_narrative_footer(clean_body)
        # Remove horizontal rules
        clean_body = re.sub(r"^\s*-{3,}\s*$", "", clean_body, flags=re.MULTILINE).strip()

        if not clean_body:
            continue

        title = sec["title"]

        if is_human_facing(title):
            continue

        # Special handling: IQ + Lineage + Scope -> keep IQ and Scope, drop Lineage narrative
        if "iq + lineage + scope" in title.lower() or "iq, lineage" in title.lower():
            clean_body = strip_lineage_subsection(clean_body)

        bucket = classify_to_bucket(title)
        if bucket is None:
            continue

        # Trim exemplars for agent def
        clean_body = trim_exemplars(title, clean_body)

        if clean_body.strip():
            buckets[bucket].append((title, clean_body))

    # Render
    body_parts = [f"# {persona_name} — machine-facing operating profile\n"]

    meta_bits = []
    if "iq" in meta:
        meta_bits.append(f"IQ: {meta['iq']}")
    for k in ("created", "locked"):
        if k in meta:
            meta_bits.append(f"{k.title()}: {meta[k]}")
    if meta_bits:
        body_parts.append("*(" + " · ".join(meta_bits) + ")*\n")

    for bucket_key, heading in BUCKET_DISPLAY_ORDER:
        entries = buckets.get(bucket_key, [])
        if not entries:
            continue
        body_parts.append(f"## {heading}\n")
        for sub_title, sub_body in entries:
            if sub_title.lower().replace(" ", "") != heading.lower().replace(" ", ""):
                body_parts.append(f"### {sub_title}\n\n{sub_body}\n")
            else:
                body_parts.append(f"{sub_body}\n")

    body = "\n".join(body_parts).rstrip() + "\n"
    return f"{header}\n{frontmatter}\n\n{body}"


def wrap_hermes_skill(agent_def: str, persona_name: str, role: str, slug: str) -> str:
    """Re-wrap a generated agent def as a Hermes Agent SKILL.md."""
    description = role if role else f"{persona_name} persona agent"
    hermes_fm = (
        "---\n"
        f"name: {slug}\n"
        f'description: "{description}"\n'
        "version: 1.0.0\n"
        "author: Dragonlight International\n"
        f"tags: [persona, {slug}]\n"
        "---\n"
    )
    # Strip the Claude Code frontmatter and HTML comment header from the agent def
    body = agent_def
    # Remove HTML comment block
    body = re.sub(r"<!--.*?-->\s*", "", body, flags=re.DOTALL)
    # Remove Claude Code YAML frontmatter (---...---)
    body = re.sub(r"^---\n.*?^---\n\s*", "", body, flags=re.MULTILINE | re.DOTALL)
    return hermes_fm + "\n" + body.strip() + "\n"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(
        description="Validate a persona soul and generate an agent definition for Claude Code or Hermes Agent."
    )
    ap.add_argument("soul_file", help="Path to the filled persona soul markdown file")
    ap.add_argument("--validate", action="store_true", help="Validate only, don't generate")
    ap.add_argument("--dry-run", action="store_true", help="Print agent def, don't write")
    ap.add_argument("--hermes", action="store_true", help="Generate a Hermes Agent skill instead of Claude Code agent")
    ap.add_argument(
        "--agents-dir",
        default=None,
        help="Output directory (default: .claude/agents or ~/.hermes/skills/<slug>)"
    )
    args = ap.parse_args()

    soul_path = Path(args.soul_file)
    if not soul_path.exists():
        print(f"File not found: {soul_path}", file=sys.stderr)
        return 1

    text = soul_path.read_text(encoding="utf-8")

    # Always validate first
    print(f"\nValidating: {soul_path.name}")
    result = validate(text)
    print(result.report())

    if not result.passed:
        print(f"\nFix the errors above and re-run.")
        return 1

    if args.validate:
        return 0

    # Parse identity
    name, role = parse_h1(text)
    meta = parse_meta(text)

    if not name or name.startswith("["):
        print("Cannot generate: persona name not set in H1.", file=sys.stderr)
        return 1

    slug = slugify(name)
    agent_def = generate_agent_def(text, name, role, meta)

    if args.hermes:
        output = wrap_hermes_skill(agent_def, name, role, slug)
        default_dir = Path.home() / ".hermes" / "skills" / slug
        out_dir = Path(args.agents_dir) if args.agents_dir else default_dir
        out_file = "SKILL.md"
        soul_file = "soul.md"
        platform = "Hermes Agent"
    else:
        output = agent_def
        out_dir = Path(args.agents_dir) if args.agents_dir else Path(".claude/agents")
        out_file = f"{slug}.md"
        soul_file = None
        platform = "Claude Code"

    if args.dry_run:
        label = f"{out_dir}/{out_file}"
        print(f"\n===== {label} =====")
        print(output)
        return 0

    # Write the agent/skill definition
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / out_file
    target.write_text(output, encoding="utf-8")

    # Copy the soul file
    if args.hermes:
        soul_dest = out_dir / soul_file
        soul_dest.write_text(text, encoding="utf-8")
    else:
        personas_dir = out_dir.parent / "personas"
        personas_dir.mkdir(parents=True, exist_ok=True)
        soul_dest = personas_dir / f"{slug}.md"
        soul_dest.write_text(text, encoding="utf-8")

    print(f"\n  GENERATED ({platform}):")
    print(f"    {'Skill' if args.hermes else 'Agent'} definition: {target}")
    print(f"    Soul file copied: {soul_dest}")
    if args.hermes:
        print(f"\n  The persona '{slug}' is now installed as a Hermes skill.")
        print(f"  Invoke it with: /skill {slug}")
    else:
        print(f"\n  The agent '{slug}' will be available as a subagent type")
        print(f"  in your next Claude Code session.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
