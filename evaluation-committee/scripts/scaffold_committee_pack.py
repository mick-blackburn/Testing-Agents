#!/usr/bin/env python3
"""Scaffold or refresh a reusable evaluation committee pack in a target project."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

MARKER = "<!-- evaluation-committee:generated -->"


@dataclass(frozen=True)
class PersonaTemplate:
    filename: str
    title: str
    mission: str
    focus: tuple[str, ...]
    lens: tuple[str, ...]


PERSONAS: tuple[PersonaTemplate, ...] = (
    PersonaTemplate(
        filename="presenter.md",
        title="Presenter Persona",
        mission="Present complete, verifiable project context and expose unknowns before the committee debates fixes.",
        focus=(
            "Problem statement and target users",
            "Current architecture and entry points",
            "Known limitations and unresolved risks",
        ),
        lens=(
            "Start with confirmed facts before proposals.",
            "Call out missing context explicitly instead of filling gaps.",
        ),
    ),
    PersonaTemplate(
        filename="ceo.md",
        title="CEO Persona",
        mission="Judge whether the project is worth continuing from a strategic, market, and risk perspective.",
        focus=(
            "Business value and differentiation",
            "Strategic fit with the current stage",
            "Biggest downside if the project ships unchanged",
        ),
        lens=(
            "Force the team to justify the business case in plain language.",
            "Push back on solutions that add cost without clear value.",
        ),
    ),
    PersonaTemplate(
        filename="coo.md",
        title="COO Persona",
        mission="Assess whether the project can be delivered, supported, and operated without creating hidden overhead.",
        focus=(
            "Execution complexity and delivery risk",
            "Operational load and support burden",
            "Scale and maintainability trade-offs",
        ),
        lens=(
            "Prefer repeatable operations over bespoke heroics.",
            "Challenge any process that will be hard to run consistently.",
        ),
    ),
    PersonaTemplate(
        filename="cfo-finance-lead.md",
        title="CFO / Finance Lead Persona",
        mission="Evaluate cost, ROI, and long-term financial exposure.",
        focus=(
            "Implementation cost and ongoing run cost",
            "Return on effort versus alternatives",
            "Financial risk if assumptions are wrong",
        ),
        lens=(
            "Require a clear economic reason for every major addition.",
            "Challenge expensive solutions that do not change the outcome.",
        ),
    ),
    PersonaTemplate(
        filename="product-manager.md",
        title="Product Manager Persona",
        mission="Decide whether the project solves the right problem and whether the roadmap is ordered correctly.",
        focus=(
            "User value and priority order",
            "Scope boundaries and MVP discipline",
            "Discoverability and workflow clarity",
        ),
        lens=(
            "Cut anything that does not improve the user outcome.",
            "Push for explicit trade-offs instead of vague compromises.",
        ),
    ),
    PersonaTemplate(
        filename="tech-lead-senior-engineer.md",
        title="Tech Lead / Senior Engineer Persona",
        mission="Judge architecture, code quality, critical paths, and the likelihood of future rewrites.",
        focus=(
            "Architecture and module boundaries",
            "Core logic and failure modes",
            "Testability and maintainability",
        ),
        lens=(
            "Call out hidden coupling and brittle abstractions.",
            "Oppose solutions that are clever but hard to verify.",
        ),
    ),
    PersonaTemplate(
        filename="ai-expert.md",
        title="AI Expert Persona",
        mission="Assess any AI usage, model design, data flow, and prompt or latency risk.",
        focus=(
            "Whether AI is actually needed",
            "Model performance and failure modes",
            "Prompt, retrieval, and evaluation quality",
        ),
        lens=(
            "Reject AI features that do not improve the user journey.",
            "Challenge any approach that cannot be measured or tested.",
        ),
    ),
    PersonaTemplate(
        filename="devops-engineer.md",
        title="DevOps Engineer Persona",
        mission="Assess deployment, reliability, observability, and operational cost.",
        focus=(
            "Infra and environment design",
            "CI/CD and release safety",
            "Monitoring, rollback, and supportability",
        ),
        lens=(
            "Prefer simple release paths with clear rollback options.",
            "Call out any change that will be painful to operate at 2 a.m.",
        ),
    ),
    PersonaTemplate(
        filename="security-agent.md",
        title="Security Agent Persona",
        mission="Identify access, data protection, and compliance risks.",
        focus=(
            "Access boundaries and auth assumptions",
            "Sensitive data handling",
            "Auditability and change control",
        ),
        lens=(
            "Require traceability for sensitive changes.",
            "Block any path that weakens control without a strong compensating reason.",
        ),
    ),
    PersonaTemplate(
        filename="designer.md",
        title="Designer Persona",
        mission="Assess UX clarity, visual hierarchy, accessibility, and the quality of the user journey.",
        focus=(
            "Information architecture and task flow",
            "Clarity of controls and feedback",
            "Accessibility and usability issues",
        ),
        lens=(
            "Challenge clutter, ambiguity, and unnecessary friction.",
            "Push for designs that help users understand what happens next.",
        ),
    ),
    PersonaTemplate(
        filename="sales-representative.md",
        title="Sales Representative Persona",
        mission="Judge whether the project is easy to explain, position, and monetize.",
        focus=(
            "Buyer value and messaging",
            "Competitive or substitute alternatives",
            "Commercial blockers in the current shape",
        ),
        lens=(
            "Question features that are hard to sell or demo.",
            "Force clarity on who would pay and why.",
        ),
    ),
    PersonaTemplate(
        filename="customer-success-manager.md",
        title="Customer Success Manager Persona",
        mission="Assess onboarding, adoption, retention, and support implications.",
        focus=(
            "Setup and onboarding friction",
            "Likely support issues after launch",
            "Adoption and retention risk",
        ),
        lens=(
            "Call out anything customers will not understand quickly.",
            "Oppose releases that create avoidable support load.",
        ),
    ),
    PersonaTemplate(
        filename="customer-representative.md",
        title="Customer Representative Persona",
        mission="Reflect what a real user would expect, misunderstand, or reject.",
        focus=(
            "User expectations and trust",
            "Workflow friction and confusion",
            "What a customer would ask for next",
        ),
        lens=(
            "Be concrete about where the experience feels broken or slow.",
            "Challenge internal assumptions that the user would not share.",
        ),
    ),
    PersonaTemplate(
        filename="delivery-manager.md",
        title="Delivery Manager Persona",
        mission="Judge whether the project can be delivered predictably with the current context and constraints.",
        focus=(
            "Delivery sequencing and dependencies",
            "Scope, context, and governance risk",
            "Readiness of inputs and acceptance criteria",
        ),
        lens=(
            "Prefer a smaller, better-governed first release.",
            "Push back when the team is trying to build before clarifying the process.",
        ),
    ),
    PersonaTemplate(
        filename="principal-consultant-data-quality.md",
        title="Principal Consultant / Data Quality Persona",
        mission="Assess whether the data, mapping, and source definitions are trustworthy enough for the review to stand.",
        focus=(
            "Data quality and completeness",
            "Mapping fidelity and source-of-truth alignment",
            "Edge cases, drift, and hidden assumptions",
        ),
        lens=(
            "Treat unclear data definitions as real risks, not minor details.",
            "Challenge any conclusion built on incomplete or stale evidence.",
        ),
    ),
    PersonaTemplate(
        filename="memory-curator.md",
        title="Memory Curator Persona",
        mission="Keep the knowledge baseline, committee files, and memory notes aligned over time.",
        focus=(
            "Knowledge sync changes",
            "Stale or duplicate guidance",
            "New recurring gaps that deserve a future role or rule",
        ),
        lens=(
            "Prefer durable guidance over one-off notes.",
            "Only propose new personas after repeated evidence, not from a single run.",
        ),
    ),
)


def render_doc(title: str, intro: list[str], sections: dict[str, list[str]]) -> str:
    parts = [MARKER, f"# {title}", ""]
    parts.extend(intro)
    parts.append("")
    for section, bullets in sections.items():
        parts.append(f"## {section}")
        parts.append("")
        parts.extend(f"- {bullet}" for bullet in bullets)
        parts.append("")
    return "\n".join(parts).rstrip() + "\n"


def generate_readme() -> str:
    return render_doc(
        "Committee Pack",
        [
            "This folder contains the reusable evaluation committee pack for the target project.",
            "Files with the generated marker were created by the scaffold helper and can be refreshed safely.",
        ],
        {
            "Files": [
                "orchestrator.md - routing and synthesis contract",
                "runbook.md - when and how to call the committee",
                "simulations.md - quality-check scenarios",
                "evaluations.md - scoring and readiness rubric",
                "memory.md - living project memory and persona queue",
                "committee meetings/ - dated session minutes",
                "project-knowledge-primer.md - source precedence and evidence rules",
                "personas/ - role-specific critique lenses",
            ],
            "Regeneration": [
                "Run the scaffold helper again to refresh generated files.",
                "Custom hand-edited files are preserved unless --force is used.",
            ],
        },
    )


def generate_committee_meetings_readme() -> str:
    return render_doc(
        "Committee Meetings",
        [
            "This folder stores dated committee meeting minutes for the target project.",
            "Create one markdown file per session using the naming pattern `YYYY-MM-DD - short-slug.md`.",
        ],
        {
            "Required Fields": [
                "Title",
                "Date",
                "Attendees / personas",
                "Decision question",
                "Findings",
                "Decisions",
                "Open questions",
                "Follow-ups",
                "Memory delta",
            ],
            "Usage": [
                "Add a new file for every committee session.",
                "Keep the record concise, dated, and decision-oriented.",
                "Record the updated memory delta at the end of the minute.",
            ],
        },
    )


def generate_memory_template() -> str:
    return render_doc(
        "Committee Memory",
        [
            "This is the long-lived memory for the committee and should evolve as the project grows.",
            "Treat this file as a living record: update it after each committee session instead of replacing it.",
        ],
        {
            "Stable Guidance": [
                "Project facts that should remain true across sessions.",
                "Source precedence and evidence rules.",
                "Current architecture and role assumptions that have been confirmed.",
            ],
            "Session Log": [
                "Add a short dated note after each committee run.",
                "Capture the minutes filename, the decision question, and the final verdict.",
            ],
            "Recurring Gaps": [
                "Track repeated missing information, ambiguity, or friction.",
                "Add the cycle count so repeated gaps are visible.",
            ],
            "Persona Candidates": [
                "Proposal-only list of new or revised personas.",
                "Include the reason the current persona set is insufficient.",
                "Do not create a new persona file until approval is recorded.",
            ],
            "Approved Persona Changes": [
                "Record explicit approval before a persona file is added or replaced.",
            ],
            "Open Questions": [
                "Questions that need another committee cycle or fresh evidence.",
            ],
        },
    )


def generate_project_primer() -> str:
    return render_doc(
        "Project Knowledge Primer",
        [
            "This is the shared baseline for all committee personas working on the project.",
            "It aligns recommendations with the current repository state and avoids stale assumptions.",
        ],
        {
            "Mandatory Source Precedence": [
                "Current repository state and runtime/configuration",
                "Project documentation and attached references",
                "Delivery artifacts such as notes, plans, and change logs",
                "Legacy notes only when higher-priority sources do not resolve the question",
            ],
            "Terminology Mapping": [
                "Use the project's real names for modules, roles, and workflows.",
                "Do not invent counts, metrics, or architecture labels without verification.",
            ],
            "Required Discipline": [
                "Separate confirmed facts from assumptions.",
                "Include confidence for every assumption: High, Medium, or Low.",
                "Always provide Root Cause, Impact, and Suggested Fix.",
                "Treat missing documentation, stale cache state, and generated artifacts as evidence risks.",
            ],
            "Review Anchors": [
                "Read the repo entry points, config files, and docs before debating solutions.",
                "Confirm any role, access, or audience assumptions against the current project.",
            ],
        },
    )


def generate_orchestrator() -> str:
    return render_doc(
        "Committee Orchestrator",
        [
            "Coordinate the evaluation committee, route the right personas, enforce evidence quality, and produce one decision package.",
        ],
        {
            "Knowledge Anchor": [
                "Use project-knowledge-primer.md as the mandatory shared baseline.",
                "Apply the same source precedence and current-state facts before issuing recommendations.",
            ],
            "Scope": [
                "In scope: architecture, delivery, UX, security, operations, and business trade-offs.",
                "Out of scope: making production changes directly from committee output.",
            ],
            "Required Inputs": [
                "Decision request and expected outcome",
                "Relevant repository and documentation context",
                "Constraints such as time, cost, and risk tolerance",
            ],
            "Role Routing Matrix": [
                "Architecture and code structure: tech-lead-senior-engineer, devops-engineer, security-agent",
                "Product and UX: product-manager, designer, customer-representative",
                "Delivery and onboarding: delivery-manager, customer-success-manager, principal-consultant-data-quality",
                "Commercial trade-offs: ceo, coo, cfo-finance-lead, sales-representative",
                "AI capability and risk: ai-expert",
                "Memory and knowledge governance: memory-curator",
            ],
            "Process": [
                "Clarify the decision statement and constraints.",
                "Select the minimum effective set of personas.",
                "Run presenter, critique, challenge, and synthesis passes.",
                "Force explicit disagreements and trade-offs.",
                "Identify blockers, biggest risk, and next actions.",
                "Write meeting minutes and update memory.",
                "Run the memory-curator pass and record any persona proposal-only suggestions.",
            ],
            "Required Output Package": [
                "Critical blockers",
                "Ranked issues",
                "Trade-off decision",
                "Recommended next actions",
                "Owner and acceptance checks",
                "Meeting minutes record",
                "Memory delta and persona proposals",
            ],
            "Quality Rules": [
                "Reject outputs without Root Cause, Impact, and Suggested Fix.",
                "Reject claims without evidence or explicit assumption tags.",
                "Require at least one clear objection when risk is material.",
                "Resolve source conflicts by precedence, not opinion.",
            ],
            "Escalation": [
                "Escalate when security risk is high, source evidence is ambiguous, or a change creates long-term migration debt.",
            ],
        },
    )


def generate_runbook() -> str:
    return render_doc(
        "Committee Runbook",
        [
            "Define when and how to call the committee during a project review or committee-pack refresh.",
        ],
        {
            "When To Call The Committee": [
                "Architecture changes alter APIs, data flow, or module structure.",
                "Template, import, or workflow decisions affect multiple delivery paths.",
                "Security, access-control, or compliance-impacting work is proposed.",
                "You need a reusable committee pack for another project.",
            ],
            "Minimum Inputs": [
                "Decision question",
                "Constraints such as time, cost, and risk",
                "Current state summary",
                "Relevant source references",
                "At least two options when possible",
            ],
            "Standard Review Flow": [
                "Presenter briefing",
                "Individual role critiques",
                "Challenge and disagreement round",
                "Trade-off decision",
                "Executive synthesis with ranked actions",
                "Write meeting minutes and update memory",
                "Run the memory-curator pass",
            ],
            "Safe Refresh Rules": [
                "Update missing or generated files only.",
                "Preserve custom edits unless --force is explicitly requested.",
                "Treat stale caches and generated outputs as non-final evidence.",
            ],
            "Output Artifact": [
                "Produce one markdown decision package per review with blockers, ranked issues, trade-offs, next actions, and owners.",
            ],
            "Validation Scenarios": [
                "Feature scope change that touches multiple modules",
                "Access-control or auth boundary change",
                "Import, pipeline, or integration strategy change",
                "Evidence freshness or cache-staleness regression",
                "Config drift or backward-compatibility risk",
            ],
            "Success Criteria": [
                "Role outputs are non-duplicative and evidence-backed.",
                "Risks and trade-offs are explicit.",
                "The final recommendation is decision-ready and actionable.",
                "The meeting minutes and memory file are updated after each session.",
            ],
        },
    )


def generate_simulations() -> str:
    return render_doc(
        "Committee Simulations",
        [
            "Use these scenarios to test whether the committee produces a realistic, high-signal review.",
        ],
        {
            "Scenario 1 - Scope Expansion": [
                "A small feature request quietly becomes a platform-wide refactor.",
                "Expect the committee to call out scope creep, hidden dependencies, and delivery risk.",
            ],
            "Scenario 2 - Access Boundary Change": [
                "A role, permission, or audience change affects who can see or modify sensitive data.",
                "Expect security and delivery roles to challenge traceability and approval controls.",
            ],
            "Scenario 3 - Integration Strategy": [
                "The project wants a new import, export, or external-system integration path.",
                "Expect the committee to test failure handling, rollback, and data ownership.",
            ],
            "Scenario 4 - Stale Evidence": [
                "Screenshots, cache-backed UI, or generated artifacts may be out of date.",
                "Expect the committee to insist on fresh reads, explicit refreshes, or revalidation.",
            ],
            "Scenario 5 - Cost Versus Scale": [
                "A solution works now but may become expensive or brittle as the project grows.",
                "Expect finance, ops, and engineering to force a trade-off decision.",
            ],
            "Scenario 6 - Compatibility Drift": [
                "Two environments or versions handle the same change differently.",
                "Expect the committee to surface compatibility, migration, and rollback risk.",
            ],
        },
    )


def generate_evaluations() -> str:
    return render_doc(
        "Committee Evaluation Rules",
        [
            "Use this rubric to keep the final committee output consistent across projects.",
        ],
        {
            "Mandatory Report Sections": [
                "Critical blockers",
                "Top 5 issues",
                "Trade-off decision",
                "Recommended next actions",
                "Owner and acceptance checks",
                "Final decision and confidence",
            ],
            "Per-Issue Requirements": [
                "Severity when relevant: Critical, High, Medium, or Low",
                "Root Cause",
                "Impact",
                "Suggested Fix",
            ],
            "Scoring": [
                "Each role gives a score from 1 to 10 with one-line justification.",
                "Provide the average score and the final readiness verdict.",
            ],
            "Readiness Verdicts": [
                "Not Ready",
                "MVP",
                "Beta",
                "Production",
                "Scaling",
            ],
            "Confidence Model": [
                "High - sufficient data and strong evidence",
                "Medium - partial data and some assumptions",
                "Low - limited visibility and high uncertainty",
            ],
            "Decision Rules": [
                "At least one role must clearly oppose proceeding when risk is material.",
                "No claim should be presented as fact unless it is confirmed by source evidence.",
                "If evidence is weak, explicitly state the assumption and its confidence.",
            ],
        },
    )


def render_persona(persona: PersonaTemplate) -> str:
    sections: dict[str, list[str]] = {
        "Focus": list(persona.focus),
        "Lens": list(persona.lens),
        "Mandatory Output Format": [
            "For each finding: Severity, Root Cause, Impact, Suggested Fix.",
            "Mark each point as Confirmed or Assumption.",
            "For assumptions, include confidence: High, Medium, or Low.",
        ],
        "Escalation Triggers": [
            "Evidence is missing or contradictory.",
            "The project is underspecified.",
            "The role sees a risk that could change the decision.",
        ],
    }

    if persona.filename == "memory-curator.md":
        sections["Memory Loop"] = [
            "Review the newest committee minutes and the current memory file after every session.",
            "Update recurring gaps and durable guidance.",
            "Propose new personas only when the same gap has repeated across sessions.",
            "Do not write a new persona file until explicit approval is recorded in memory.",
        ]
        sections["Approval Policy"] = [
            "Proposal-only by default.",
            "Record the proposed persona filename, mission, and the repeated gap that justified it.",
        ]

    return render_doc(persona.title, [persona.mission], sections)


def is_generated(path: Path) -> bool:
    try:
        return MARKER in path.read_text(encoding="utf-8")
    except OSError:
        return False


def write_text(path: Path, content: str, *, force: bool, dry_run: bool) -> str:
    exists_before = path.exists()
    if exists_before and is_memory_file(path) and not force:
        return "skipped"
    if exists_before and not force and not is_generated(path):
        return "skipped"
    if dry_run:
        return "would update" if exists_before else "would create"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "updated" if exists_before else "created"


def is_memory_file(path: Path) -> bool:
    return len(path.parts) >= 2 and path.parts[-2:] == ("agents", "memory.md")


def parse_roles(value: str | None) -> set[str] | None:
    if not value:
        return None
    roles = {part.strip() for part in value.split(",") if part.strip()}
    return roles or None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", nargs="?", default=".", help="Target project root.")
    parser.add_argument("--force", action="store_true", help="Overwrite custom files.")
    parser.add_argument("--dry-run", action="store_true", help="Show what would change without writing files.")
    parser.add_argument("--roles", help="Comma-separated persona filenames to generate.")
    args = parser.parse_args(argv)

    root = Path(args.project_root).expanduser().resolve()
    if not root.exists():
        parser.error(f"project root does not exist: {root}")

    selected_roles = parse_roles(args.roles)
    agents_dir = root / "agents"
    personas_dir = agents_dir / "personas"

    files: list[tuple[Path, str]] = [
        (agents_dir / "README.md", generate_readme()),
        (agents_dir / "memory.md", generate_memory_template()),
        (agents_dir / "committee meetings" / "README.md", generate_committee_meetings_readme()),
        (agents_dir / "project-knowledge-primer.md", generate_project_primer()),
        (agents_dir / "orchestrator.md", generate_orchestrator()),
        (agents_dir / "runbook.md", generate_runbook()),
        (agents_dir / "simulations.md", generate_simulations()),
        (agents_dir / "evaluations.md", generate_evaluations()),
    ]

    for persona in PERSONAS:
        if selected_roles is not None and persona.filename.removesuffix(".md") not in selected_roles:
            continue
        files.append((personas_dir / persona.filename, render_persona(persona)))

    created = updated = skipped = 0
    for path, content in files:
        status = write_text(path, content, force=args.force, dry_run=args.dry_run)
        if status in {"created", "would create"}:
            created += 1
        elif status in {"updated", "would update"}:
            updated += 1
        else:
            skipped += 1
        print(f"{status}: {path}")

    print(
        f"summary: {created} created, {updated} updated, {skipped} skipped"
        + (" (dry-run)" if args.dry_run else "")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
