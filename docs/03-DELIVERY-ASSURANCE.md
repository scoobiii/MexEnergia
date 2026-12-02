# MEX Energia | Delivery Plan & Assurance Framework

> **GOS3** — Owner: PMO / Delivery Lead (to appoint) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: DRAFT
> Artifact: `docs/03-DELIVERY-ASSURANCE.md` | Gate: G0-G6 | Sprint dates and capacity remain unbaselined.

## 1. Delivery model

Use stage-gated agile delivery: short engineering/software increments inside controlled phase gates. Each work package has an owner, inputs, outputs, acceptance criteria, dependencies, risk and evidence. Sprint completion does not imply gate approval.

## 2. Programme workstreams

| Workstream | Scope | Primary output |
|---|---|---|
| WS0 Product & system definition | Use cases, PRD, boundaries, SLOs | Approved requirements baseline |
| WS1 DataIX architecture | Electrical, thermal, compute, network, security | System architecture and interface baseline |
| WS2 Engineering platform | VUC, HIX, ParametrIX, OIX, TURBIX | Verified engineering workflow |
| WS3 Turbine demonstrator | Supplier data, ethanol feasibility, CAD/CAE/CAM | Reviewed turbine dossier |
| WS4 Absorption chiller | Thermal balance, chiller, piping, controls | Reviewed chiller dossier |
| WS5 Compute demonstrator | GPU cluster, liquid cooling, BESS/UPS, FAT/SAT | Measured demonstrator |
| WS6 Site & investment | PIT, SJC/Mauá, customer, funding, business plan | Investment decision pack |
| WS7 Frontier R&D | Photonics/optical/quantum roadmap | TRL and benchmark plan |

## 3. Sprint / PR sequence

| Sprint | Planned PRs | Exit deliverable | State |
|---|---|---|---|
| S0 — Definition | MEX-001, 002, 003 | PRD, architecture, engineering/TCO baseline | Planned |
| S1 — Platform | MEX-004, 005, 006 | Integration contracts, VUC evidence and workflow tests | Planned |
| S2 — Turbine | MEX-007, 008 | Controlled input pack and reviewed turbine dossier | Planned |
| S3 — Chiller | MEX-009, 010 | Thermal integration and chiller dossier | Planned |
| S4 — Compute | MEX-011, 012, 013 | Rack, electrical/cooling design, FAT/SAT and benchmarks | Planned |
| S5 — Site & business | MEX-014, 015, 016 | PIT/site/customer diligence and five-year case | Planned |
| S6 — Frontier | MEX-017, 018 | Research roadmap and benchmark/partner plan | Planned |

The registry is the planning source for future PRs; only GitHub objects prove an actual PR exists. At this baseline, PR #1 is the umbrella documentation PR; MEX-001..018 remain planned unless their individual GitHub PRs are opened.

## 4. Definition of Ready

A work item may enter implementation when:
- Problem statement and user/customer are identified.
- Scope, exclusions, owner and dependencies are explicit.
- Acceptance criteria are testable and linked to requirements.
- Input data is controlled and licensed for intended use.
- Safety/security/privacy implications are screened.
- Design assumptions and units are explicit.

## 5. Definition of Done

A work item is done only when:
- Deliverables are committed and reviewed.
- Automated tests/checks relevant to the change pass.
- Evidence is reproducible and linked to source/configuration.
- Requirements traceability is updated.
- Risks and deviations are dispositioned.
- Human approver signs where required.
- Documentation and change log are updated.

## 6. Quality assurance and test strategy

Separate gates are required for:
1. Documentation and schema validation.
2. Unit and component tests.
3. API/contract and integration tests.
4. Frontend and backend functional tests.
5. Security, dependency and secret scanning.
6. Performance, load, soak and stress tests.
7. Hardware-in-the-loop / lab tests where applicable.
8. FAT and SAT with calibrated instruments and signed protocols.
9. Independent engineering review and safety acceptance.

Report coverage with numerator/denominator, scope, exclusions and tool/version. A 100% line/branch coverage target applies only to defined software code scope; it does not establish correctness, model accuracy, physical safety or certification.

## 7. Stage-gate evidence

| Gate | Evidence pack | Approval |
|---|---|---|
| G0 | PRD, use cases, system boundary, requirements traceability, owners | Sponsor + Product + Engineering |
| G1 | Architecture, interface control documents, energy/thermal balance, hazard review | Engineering Authority |
| G2 | Calculations, CAD/CAE, verification/validation plan, supplier inputs | Discipline leads + independent reviewer |
| G3 | Released drawings/BOM, manufacturing and inspection plans, safety approvals | Engineering Authority + manufacturer |
| G4 | FAT/SAT results, calibrated measurements, defect log, VUC package | Test lead + Engineering Authority |
| G5 | Site/utility evidence, customer demand, commercial terms, financial model | Sponsor + Finance + Legal |
| G6 | Investment memo, funding, permits, risk acceptance and signed decision | Investment authority |

## 8. Reporting KPIs

- Delivery: milestone variance, throughput, blocked days, rework.
- Quality: escaped defects, review findings, evidence completeness, test pass rate.
- Engineering: requirements coverage, analysis verification/validation status, unresolved safety actions.
- Compute: measured workload throughput, availability, energy per workload, PUE/WUE.
- Commercial: qualified pipeline, LOI-to-paid-pilot conversion, utilization, gross margin.
- Finance: committed/actual/forecast CAPEX and OPEX, cash runway, scenario variance.
