# MEX Energia | Commercial & Financial Model Framework

> **GOS3** — Owner: Finance Lead (to appoint) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: FRAMEWORK — no validated financial inputs.
> Artifact: `docs/06-COMMERCIAL-FINANCIAL-MODEL.md` | Gate: G5/G6.

## 1. Purpose

Define the evidence and model structure required for a five-year business plan. This document intentionally contains no fabricated CAPEX, OPEX, revenue, tariff, utilization, IRR or payback figures.

## 2. Revenue model

| Revenue stream | Unit of sale | Key drivers | Validation evidence |
|---|---|---|---|
| GPU capacity | GPU-hour / reserved GPU-month | GPU type, utilization, SLA, energy, support | Paid pilot, customer usage and price |
| AI inference | Request, token or capacity tier | Model, throughput, latency, utilization | Production-like benchmark and customer contract |
| HPC/CAE | Compute-hour / project | CPU/GPU mix, licence, queue, storage | Workload benchmark and quote |
| Managed infrastructure | Rack / kW / service-month | Power density, redundancy, cooling, support | Customer RFP/contract |
| Engineering services | Project / engineering hour | Scope, liability, review and toolchain | Signed statement of work |
| Energy/thermal services | Contracted service / measured outcome | Site conditions, fuel, tariff, efficiency | Metered baseline and commercial agreement |
| R&D contracts | Milestone / grant / project | Eligibility, co-funding, IP | Award or signed contract |

## 3. CAPEX categories

Land/site preparation; modular/container structure; electrical substations and switchgear; rectifiers/converters/DC distribution; UPS/BESS/PCS; generators/turbine only if justified; chillers/CDUs/pumps/heat rejection; racks/servers/GPUs/storage/network; fibre/connectivity; fire detection/suppression; physical and cyber security; engineering, permitting, commissioning, spares and contingency.

Each line requires quantity, unit cost, quote date, supplier, lead time, taxes, currency, warranty, exclusions and confidence level.

## 4. OPEX categories

Electricity energy and demand charges; fuel; water and wastewater; cooling consumables; connectivity; software and support licences; staffing and on-call; maintenance; insurance; rent/property tax; security; compliance; financing; refresh/depreciation; spare parts and end-of-life.

## 5. Core calculations and definitions

- IT load (kW) = measured or specified load of IT equipment at defined boundary.
- Facility load (kW) = IT + cooling + electrical losses + lighting + auxiliaries at the agreed meter boundary.
- PUE = total facility energy / IT equipment energy over the same period and boundary.
- WUE = water consumed / IT energy over the same period and boundary, with units explicitly stated.
- GPU utilization = productive GPU time / available GPU time, with maintenance and reserved capacity rules stated.
- Contribution margin = revenue less directly attributable variable costs, with cost allocation documented.
- BESS usable energy depends on nameplate energy, SOC window, degradation, conversion losses, temperature and reserve policy.
- Thermal recovery must account for exhaust conditions, heat exchanger losses, pressure drop, auxiliary power and competing heat uses.

Do not double count recovered heat between absorption cooling, TIAC or other thermal services. Do not treat BESS as eliminating demand charges without tariff and dispatch evidence.

## 6. Required model tabs / schedules

1. Assumptions and source log.
2. Demand pipeline and customer conversion.
3. Compute capacity, utilization and pricing.
4. Energy balance and hourly load profile.
5. Thermal balance and cooling loads.
6. BESS sizing, degradation and dispatch.
7. CAPEX schedule and replacement cycles.
8. OPEX and staffing.
9. Revenue build-up and gross margin.
10. Cash flow, working capital, tax and financing.
11. Base/upside/downside cases and sensitivities.
12. Risk-adjusted investment metrics and decision summary.

## 7. Sensitivities

At minimum: power tariff, demand charge, PUE, utilization, GPU price/refresh, hardware cost, FX, interest rate, fuel cost/availability, water cost, cooling performance, construction delay, customer concentration and contract duration.

## 8. Model governance

Every input has value, unit, source, date, owner, confidence and scenario. Separate measured data, supplier quotes, public benchmarks, management assumptions and placeholders. Lock formulas, review formula integrity and independently challenge material assumptions before G6.
