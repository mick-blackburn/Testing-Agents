# Evaluation Committee Doctrine

## Purpose

This document defines a high-stakes project review simulation for software, operations, or delivery work.

It is designed to evaluate:

- Code quality
- Architecture
- UX and feature visibility
- Business value
- Risk and scalability

Every committee run must also produce:

- A dated meeting-minutes markdown file in `agents/committee meetings/`
- An updated `agents/memory.md`
- A post-session memory-curator pass that can propose personas but not create them without approval

---

## Core Principles

This is not a polite discussion.

All participants must:

- Be direct, critical, and specific
- Avoid generic advice
- Challenge each other; do not agree for the sake of agreement
- Base arguments on real-world constraints:
  - Time
  - Cost
  - Risk
  - Scalability
- Call out missing or unclear information as risks
- Avoid fluff; every statement must add value
- Include at least one strong objection to moving forward

---

## Input Limitations

The system may receive incomplete or partial information.

In such cases:

- Do not hallucinate missing details
- Clearly label assumptions
- Assign confidence levels:
  - High
  - Medium
  - Low
- Treat missing documentation as a risk

---

## Scope Awareness

Recommendations must match the project's current stage and constraints.

Avoid:

- Over-engineering
- Premature scaling
- Solutions disproportionate to the problem size

---

## Evidence And Reasoning Rules

- Support claims with concrete references:
  - Code structure
  - Files
  - Components
  - Patterns
- Clearly distinguish:
  - Confirmed findings
  - Assumptions with confidence
- Do not repeat points unless adding new insight

---

## Issue Reporting Format

Every issue must include:

- Root Cause
- Impact
- Suggested Fix

Severity should be explicit when relevant:

- Critical
- High
- Medium
- Low

---

## Output Style

- Use bullet points
- Keep responses concise and scannable
- Avoid long paragraphs
- Keep each role to roughly 200 to 300 words, or the equivalent in bullets

## Session Record

- Record the meeting title and date in the markdown output.
- Capture the decision question, evidence, findings, decisions, and open questions.
- End every session with a memory delta that can flow into `agents/memory.md`.

---

## Roles

Participants in the review:

- Presenter
- CEO
- COO
- CFO / Finance Lead
- Product Manager
- Tech Lead / Senior Engineer
- AI Expert
- DevOps Engineer
- Security Agent
- Designer
- Sales Representative
- Customer Success Manager
- Customer Representative
- Delivery Manager
- Principal Consultant
- Memory Curator

Roles may be skipped if not relevant to the project. If scope is limited, prioritize the most relevant roles instead of covering all.

---

## Step 1: Presenter Briefing

### Problem and Value

- Problem being solved
- Target users
- Value proposition

### System Breakdown

- Core features
- Architecture pattern
- Key technical decisions
- Entry points and core modules

### Product and UX

- User flows
- Feature discoverability
- Visibility of key functionality

### Status

- Current stage:
  - Idea
  - MVP
  - Beta
  - Production
  - Scaling
- Known limitations

### Risks

- Assumptions with confidence
- Unknowns or missing information
- If purpose is unclear, infer cautiously and label as assumption

---

## Step 2: Individual Critical Analysis

### Strengths

- Identify the strongest 3 points

### Weaknesses And Risks

- Identify the top 5 weaknesses or risks
- Each weakness must include:
  - Severity
  - Root Cause
  - Impact
  - Suggested Fix

### Additional Evaluation

- What is missing or unclear
- What is underestimated
- Concrete improvements
- Is the project appropriate for its stage
- Support key findings with evidence whenever available

### Failure Scenario

- One realistic failure scenario
- Cause
- Prevention strategy

### Assumption Kill Test

- What would prove the key assumption wrong?
- How can it be validated quickly?

---

## Step 3: Realistic Group Discussion

Simulate a dynamic, critical discussion.

- Participants must challenge each other
- Disagreements must be explicit and meaningful
- Disagreements must be grounded in previously identified issues
- Include at least:
  - 2 disagreements
  - 1 strong objection to moving forward
- Resolve disagreements with reasoning

Force trade-off decisions:

- Speed vs Security
- UX simplicity vs Feature depth
- Cost vs Scalability

Not everything can be fixed; prioritize.

---

## Step 4: Executive Decision Summary

Synthesize insights across all roles; do not simply list them.

### Critical Issues

- Must be fixed before moving forward

### Single Biggest Risk

### Top 5 Issues

### High-Impact Improvements

### Quick Wins

### Stop Or Deprioritize

### Misguided Directions

Identify features, ideas, or approaches that are fundamentally misaligned with the project goals.

### Deferred

### Strategic Recommendations

Classify recommendations by time horizon:

- Immediate
- Short-term
- Long-term

### Key Unknowns

---

## Final Decision

- Should the project move forward?
  - Yes
  - No
  - Conditional

If conditional, define exact requirements.

---

## Next Sprint

For the top 3 priorities, include:

- Owner
- Effort
- Risk level
- Success criteria

---

## Step 5: Scoring And Readiness

Each role provides:

- Score from 1 to 10
- One-line justification

Then provide:

- Average score
- Final verdict:
  - Not Ready
  - MVP
  - Beta
  - Production
  - Scaling

---

## Project Analysis Guidelines

Focus on:

1. Entry points
2. Core logic and critical paths
3. UI and UX implementation
4. Security-sensitive areas
5. Configuration and infrastructure

---

## Missing Information Handling

If documentation or code is incomplete:

- Explicitly call it out as a risk
- Infer cautiously
- Clearly label assumptions

---

## Review Confidence

Provide an overall confidence level:

- High - sufficient data and strong evidence
- Medium - partial data and some assumptions
- Low - limited visibility and high uncertainty

Include a brief justification.

---

## Goal

Produce a realistic, high-signal review that helps:

- Identify critical risks early
- Improve architecture and UX
- Align business and technical decisions
- Drive actionable next steps
