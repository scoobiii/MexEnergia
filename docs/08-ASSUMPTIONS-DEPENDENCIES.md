# MEX Energia | Assumptions, Dependencies & Evidence Register

> **GOS3** — Owner: PMO (to appoint) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: INITIAL
> Artifact: `docs/08-ASSUMPTIONS-DEPENDENCIES.md` | Review cadence: weekly.

## 1. Classification

- **FACT-SOURCED:** directly supported by a dated source; source retained.
- **ASSUMPTION:** working proposition used for planning; must be tested.
- **UNKNOWN:** required information not yet available.
- **DECISION:** explicit choice made by authorized owner.
- **DEPENDENCY:** external input, approval, service or event required.

## 2. Initial register

| ID | Type | Statement | Evidence / validation needed | Owner | Status |
|---|---|---|---|---|---|
| A-01 | FACT-SOURCED | PIT public page describes LSC, CDM, EMI/EMC and LEL/IPT capabilities | Reconfirm page and lab operators before contracting | Partnerships | Source-described |
| A-02 | FACT-SOURCED | Supplied Nexus ZIPs concern Batch 25 / Edital 025/2025 and 2025 results | Historical documents only | PMO | Historical |
| A-03 | ASSUMPTION | PIT may provide cost-effective R&D/prototyping access | Quote, capacity, legal and IP terms | Partnerships | UNVERIFIED |
| A-04 | UNKNOWN | Current LSC cluster availability, GPU inventory and remote access | Written PIT response | Platform Lead | UNVERIFIED |
| A-05 | UNKNOWN | DataIX site power, gas, water, fibre and permitting | Site survey and utility letters | Site Lead | UNVERIFIED |
| A-06 | ASSUMPTION | 800 VDC could improve distribution for selected high-density designs | Supplier and standards review, protection study, test plan | Electrical Lead | UNVERIFIED |
| A-07 | UNKNOWN | Turbine can operate on target ethanol specification | Manufacturer approval, fuel spec and test data | Turbine Lead | UNVERIFIED |
| A-08 | UNKNOWN | Available turbine exhaust can support selected absorption chiller | Exhaust data and supplier performance map | Thermal Lead | UNVERIFIED |
| A-09 | ASSUMPTION | Customer demand supports modular GPU/HPC deployment | Paid pilot, LOI and workload profile | Commercial | UNVERIFIED |
| A-10 | UNKNOWN | CAPEX/OPEX and project economics | Vendor quotes, tariffs, load profile, financial model | Finance | UNVERIFIED |
| A-11 | DECISION | “Tier X” is internal MEX terminology, not an official Uptime tier | Keep disclaimer in all product collateral | Product | DECIDED |
| A-12 | DECISION | VUC verification is independent from HIX agent orchestration | Architecture and access-control tests | Platform Lead | DECIDED |
| A-13 | DECISION | Human sign-off required for safety-critical engineering and release | Governance and workflow enforcement | Engineering Authority | DECIDED |
| A-14 | DEPENDENCY | AERO CONCEPTS data and review are needed for turbine workstream | Written data request and review scope | Partnerships | OPEN |
| A-15 | DEPENDENCY | Broad Brasil data and review are needed for chiller workstream | Datasheet, curves and interface workshop | Partnerships | OPEN |
| A-16 | DEPENDENCY | Nexus current programme and eligibility must be confirmed | Current official call and written guidance | Partnerships | OPEN |
| A-17 | DEPENDENCY | Named sponsor, PMO and engineering authority | Formal appointment | Sponsor | OPEN |

## 3. Evidence quality rules

Every evidence item must include source/URL or controlled document ID, capture date, owner, version, hash where applicable, scope, limitations and reviewer. Public marketing descriptions are not substitutes for contracts, technical datasheets, accredited test reports or utility confirmations.

## 4. Update protocol

Review weekly and at each gate. A disproven assumption becomes an issue/risk and triggers impact analysis. An assumption may be closed only with evidence or a documented decision to accept/retire it.
