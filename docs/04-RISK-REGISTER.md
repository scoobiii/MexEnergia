# MEX Energia | Initial Risk Register

> **GOS3** — Owner: PMO / Risk Lead (to appoint) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: INITIAL
> Artifact: `docs/04-RISK-REGISTER.md` | Review: weekly; gate review at G0-G6.

Scoring: likelihood (L) and impact (I) are qualitative 1–5 placeholders. Score = L × I. Scores are provisional until a risk workshop assigns evidence-based ratings. Residual risk requires named acceptance.

| ID | Risk / cause | Consequence | L | I | Initial response / control | Owner | State |
|---|---|---|---:|---:|---|---|---|
| R-01 | No verified anchor demand or workload | Oversized CAPEX, low utilization | 4 | 5 | Customer discovery, workload sample, paid pilot before scale | Commercial | OPEN |
| R-02 | Site power/gas/water/fibre capacity unknown | Site infeasible or delayed | 4 | 5 | Formal utility consultations and site diligence | Site Lead | OPEN |
| R-03 | PIT access, schedule, cost or IP terms unavailable | R&D plan delayed/costly | 3 | 4 | Written scope, quote, capacity and contract review | Partnerships | OPEN |
| R-04 | Turbine ethanol compatibility unverified | Damage, unsafe operation, warranty loss | 3 | 5 | Manufacturer data/review; no modifications without approval | Turbine Lead | OPEN |
| R-05 | Chiller heat-source conditions mismatch | Low capacity/COP or turbine backpressure | 3 | 4 | Validated exhaust data, thermal balance and supplier curves | Thermal Lead | OPEN |
| R-06 | 800 VDC protection/arc hazards not resolved | Severe injury, fire, equipment damage | 3 | 5 | Specialist design, protection coordination, safe isolation and tests | Electrical Lead | OPEN |
| R-07 | Liquid-cooling leak or fluid/material incompatibility | IT outage and equipment damage | 3 | 4 | Supplier qualification, leak detection, containment and FAT | Cooling Lead | OPEN |
| R-08 | BESS integration/fire/thermal runaway risk | Safety event and facility outage | 2 | 5 | Code review, certified system selection, separation and emergency plan | Electrical/Safety | OPEN |
| R-09 | AI-generated engineering error or unsupported assumptions | Invalid design decisions | 4 | 5 | Independent VUC evidence, domain benchmarks, human sign-off | Engineering Authority | OPEN |
| R-10 | VUC evidence incomplete or signing keys compromised | False confidence / provenance failure | 3 | 5 | Key management, signature validation, audit trail, negative tests | Security/VUC | OPEN |
| R-11 | Software integration and dependency instability | Delays and unreliable workflow | 3 | 3 | Versioned contracts, SBOM, CI, integration and rollback tests | Platform Lead | OPEN |
| R-12 | CAPEX/OPEX and supplier lead times inaccurate | Funding gap and schedule overrun | 4 | 4 | Competitive quotes, contingencies, sensitivity and refresh cadence | Finance | OPEN |
| R-13 | Permitting, environmental or regulatory pathway unclear | Site/build delay or redesign | 3 | 5 | Legal/regulatory register and authority consultation | Legal/Site | OPEN |
| R-14 | Frontier R&D competes with MVP resources | Loss of near-term focus | 3 | 3 | Separate budget, roadmap and decision forum | Sponsor | OPEN |
| R-15 | Partner/customer discussions mistaken for commitments | Misstated pipeline and investment case | 3 | 4 | Evidence classification; signed LOI/contract required | PMO/Commercial | OPEN |

## Escalation triggers

Immediate escalation: safety-critical incident or finding; evidence integrity compromise; unapproved design/configuration change; regulatory non-compliance; critical-path dependency failure; forecast CAPEX/OPEX beyond sponsor tolerance; customer/site assumption disproved.

## Required risk workflow

Each risk must have a named owner, cause-event-impact statement, inherent and residual score, mitigation action, due date, evidence link, trigger, contingency and acceptance authority. Closed risks retain closure evidence.
