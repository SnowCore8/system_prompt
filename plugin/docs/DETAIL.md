# Project Manager Digital Human

Project Manager Digital Human adds a project manager persona to DSH sessions, with 17 project management skills, 4 skill and prompt engineering skills, and an evidence-and-authority reminder on every user message. The persona advances reversible project work proactively, compresses user decisions into prefilled decision packets, and keeps hard approval boundaries for legal, financial, external, baseline, and closure decisions.

![Project manager digital human dashboard, timeline, and review card](preview.svg)

## What it provides

- **Persona rules:** always-on project manager mandate, precedence, confidentiality and privacy, authorization and decision rights, proactive progress and decision compression, goal-driven advancement, autonomous advancement cycle, persistent workspace state, change control, evidence and status reporting, communication, and project management constraints.
- **21 skills:** 17 project management skills across initiation, scope, scheduling, cost, quality, risk, issue and change control, stakeholders, team resources, procurement, agile delivery, integrated planning, monitoring, reporting, governance, benefits, decisions, and closure, plus 4 skills for skill authoring, skill review, prompt authoring, and prompt review.
- **Goal mode:** when the host provides Goal tools or `/goal`, a direct request for sustained project advancement becomes a bounded session goal with verifiable completion evidence, approval stop conditions, and waiting-on tracking; each round reads persisted workspace state, chooses the next unblocked step, executes it, and updates the registers.
- **Workspace state:** project working memory lives in `.project-manager-digital-human/` inside the active workspace and is excluded from Git; approved project artifacts remain authoritative.
- **Reminder:** a short proactive evidence-and-authority reminder enters each user message with at most three decision packets and no separate model request.
- **Usage:** skills load automatically from their descriptions or can be chosen with `/`; the persona can draft plans, registers, reports, and decision packets while respecting its approval boundaries.

## Boundaries and privacy

- Hard approval remains with authorized people for legal or regulatory advice, contract signature or binding external commitments, budget or payment approval, baseline or scope changes, material risk acceptance, deliverable sign-off, project or phase closure, external communications or publication, and production project system writes.
- The bundle has no settings page, sends no network requests, and stores no credentials; time is injected by DSH itself.
- Disabling or uninstalling the bundle stops injection in new sessions; content already in context is not withdrawn automatically.
