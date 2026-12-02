# MEX Energia | Governance & Target Operating Model

> **GOS3** — Owner: Programme Management Office (to appoint) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: DRAFT
> Artifact: `docs/02-GOVERNANCE-OPERATING-MODEL.md` | Gate: G0 | Decision rights are proposed, not yet appointed.

## 1. Governance principles

- One accountable owner per deliverable, requirement, risk and decision.
- Separation of duties: the agent that generates an artefact cannot be its sole approver.
- Independent VUC verification; engineering authority retains technical accountability.
- Evidence-led status: PASS / FAIL / UNVERIFIED; no inferred approvals.
- Safety, security, legal and financial controls are embedded in delivery, not deferred to the end.
- Planned PRs, sprints and milestones are not reported as completed work.

## 2. Proposed governance forums

| Forum | Cadence | Purpose | Required output |
|---|---|---|---|
| Executive steering committee | Monthly / at gates | Scope, funding, risk appetite, Go/Hold/No-Go | Decision log |
| Programme review / PMO | Weekly | Schedule, dependencies, RAID, actions | Weekly status pack |
| Engineering design authority | At design reviews | Requirements, interfaces, safety, configuration | Signed design decision record |
| Quality & VUC review | Each evidence package | Provenance, reproducibility, verification | Evidence report |
| Commercial & investment review | Monthly / G5-G6 | Demand, unit economics, funding | Updated business case |

## 3. Proposed RACI

Roles are placeholders until named people are appointed.

| Activity | Sponsor | PMO | Engineering Authority | Product/Commercial | VUC/Quality | Suppliers/Partners |
|---|---|---|---|---|---|---|
| Charter and funding | A | R | C | C | I | I |
| PRD and requirements | I | R | A | R | C | C |
| System architecture | I | R | A | C | C | C |
| CAD/CAE/CAM release | I | C | A | I | C | C |
| Evidence verification | I | C | C | I | A/R | I |
| Safety case and commissioning | I | C | A/R | I | C | C |
| Customer validation | I | C | C | A/R | I | C |
| Investment decision | A | R | C | R | C | I |

R = Responsible; A = Accountable; C = Consulted; I = Informed. A single accountable role must be assigned for each decision.

## 4. Decision rights and engineering authority

Human approval is mandatory for:
- Safety-critical design, hazard acceptance and risk residuals.
- Turbine fuel, combustion, control and rotating machinery changes.
- Pressure systems, thermal circuits and chemical/working-fluid hazards.
- High-voltage AC/DC, 800 VDC architecture, protection, grounding and energization.
- Manufacturing release, inspection acceptance and nonconformance disposition.
- FAT/SAT acceptance, commissioning, production release and operational changes.

AI may draft, model, simulate within approved boundaries, test software and compile evidence. AI may not self-approve, bypass interlocks, issue a safety certification or authorize fabrication/operation.

## 5. Change and configuration control

Every baseline change records: change ID, requester, rationale, affected requirements/interfaces, safety/cost/schedule impact, reviewers, decision, revision and evidence. Supplier drawings, CAD models, simulation inputs and firmware/software versions are controlled configuration items.

## 6. Reporting

Weekly status pack:
- Overall status with evidence and confidence.
- Milestones planned vs actual.
- Deliverables accepted / in review / blocked.
- Critical-path dependencies.
- Top risks, issues, assumptions and decisions (RAID).
- Change requests and decisions due.
- Budget committed/actual/forecast once approved.

## 7. Escalation

Immediate escalation for safety-critical defect, suspected evidence tampering, security incident, regulatory breach, uncontrolled scope or cost/schedule variance beyond sponsor thresholds. Thresholds must be set at G0.
