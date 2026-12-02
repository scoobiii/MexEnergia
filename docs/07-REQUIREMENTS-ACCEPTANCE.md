# MEX Energia | Requirements Traceability & Acceptance Baseline

> **GOS3** — Owner: Product + Engineering Authority (to appoint) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: BASELINE TEMPLATE
> Artifact: `docs/07-REQUIREMENTS-ACCEPTANCE.md` | Gate: G0-G4.

## 1. Requirement record format

Each requirement must have: ID, statement using “shall”, rationale, source, owner, priority, verification method, acceptance threshold, system boundary, safety classification, dependencies, revision and evidence link.

## 2. Initial requirement domains

| ID range | Domain | Example requirement to baseline | Verification evidence |
|---|---|---|---|
| REQ-PROD | Product/use cases | Supported workloads, user classes and service levels shall be defined | Approved PRD and customer validation |
| REQ-POWER | Electrical | AC/DC topology, protection, grounding, isolation and fault response shall be documented | Approved studies, design review and test reports |
| REQ-800V | DC distribution | 800 VDC shall remain a design option until supplier, safety and standards review is complete | Interface review, hazard analysis, qualification tests |
| REQ-COOL | Cooling | Cooling architecture shall meet defined IT heat load and operating envelope | Thermal calculations, CFD validation and FAT/SAT |
| REQ-BESS | Storage | BESS shall meet specified backup/dispatch duty within SOC, degradation and safety limits | Supplier data, sizing model, protection and functional tests |
| REQ-COMP | Compute | Compute capacity shall meet named workload throughput and latency targets | Reproducible benchmark and utilization evidence |
| REQ-NET | Network/storage | Network and storage shall meet bandwidth, latency, availability and recovery requirements | Load tests and fault injection |
| REQ-SEC | Security | Identity, tenant isolation, secrets, logging, backup and incident controls shall be specified | Threat model, security tests and audit |
| REQ-VUC | Evidence | Released artefacts shall have provenance, hashes, versions and verification results | VUC verification report |
| REQ-HUMAN | Human authority | Safety-critical releases shall require named human approval | Signed design/release record |
| REQ-OPS | Operations | Monitoring, incident, maintenance, spare and recovery procedures shall be tested | Runbooks, exercises and operational acceptance |
| REQ-FRONT | Frontier R&D | Frontier milestones shall have TRL, benchmark and research evidence | Research plan and benchmark report |

These are requirement categories and draft statements, not approved numeric specifications.

## 3. Verification methods

- Inspection: document, drawing, configuration or installation inspection.
- Analysis: hand calculation, simulation, model or trade study with assumptions and uncertainty.
- Demonstration: functional operation under defined conditions.
- Test: controlled procedure, calibrated equipment, recorded results and pass/fail thresholds.

For CAE, record solver/version, geometry revision, mesh, boundary conditions, material properties, convergence criteria, sensitivity, validation reference and uncertainty.

## 4. Acceptance record

| Field | Required content |
|---|---|
| Requirement ID | Unique ID |
| Test/procedure ID | Controlled revision |
| Configuration | Hardware/software/drawing/firmware versions |
| Conditions | Ambient, load, fluid, voltage, operating point |
| Instrumentation | ID, calibration status, uncertainty |
| Expected result | Numeric threshold and tolerance |
| Actual result | Raw data and derived result |
| Disposition | PASS / FAIL / UNVERIFIED / WAIVED |
| Reviewer | Named independent reviewer |
| Approval | Authorized human approver and date |

## 5. Software assurance versus physical assurance

Software test coverage is reported with exact scope and method. It is not a proxy for engineering accuracy, safety, hardware reliability, thermal performance, electrical compliance or certification. Physical claims require calculations, validated models, inspections and tests appropriate to the hazard and applicable regulation.
