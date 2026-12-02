# MEX Energia | CAPEX, OPEX, ROI, Valuation & Capital Markets

> **GOS3** — Owner: CFO / Investment Lead (a designar) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: DRAFT — investment case not validated.
> Artifact: `docs/12-CAPEX-OPEX-ROI-VALUATION-CAPITAL-MARKETS.md` | Consumers: Board, shareholders, finance, vertical CEOs, investors, auditors, legal counsel.
> Dependencies: supplier quotations, site and utility studies, customer contracts, engineering baselines, tax/legal opinions and audited financials.
> Gate: G5 investment committee; no offer, valuation opinion, listing eligibility or investment recommendation is constituted by this document.

## 1. Executive decision

Proposed structure: MEX Energia S.A. as the parent holding and commercial integrator; operating subsidiaries by vertical; project-specific SPEs where asset, financing, customer contract or risk ring-fencing justifies them.

The parent may raise equity/debt, allocate approved capital, hold controlling interests, own or license group IP, and contract integrated solutions. Each subsidiary must have its own budget, management accounts, contracts, asset register, risk register and measurable operating KPIs.

The prior 90/10 proposal is retained only as a **capital-allocation hypothesis**:
- 90% of gross capital proceeds: ring-fenced project budgets, released against approved milestones.
- Up to 10%: parent-company development, programme management, commercial integration and corporate costs, only where disclosed, budgeted, contractually supportable and permitted by the financing instrument.
- The 10% is not automatically profit, placement commission, distributable cash or a guaranteed fee. No double charging between parent and subsidiaries. Related-party transactions require arm's-length support and governance approval.

## 2. Portfolio and capital allocation baseline

The following percentages are a provisional allocation of the 90% project pool, not share ownership, valuation, guaranteed CAPEX or supplier commitments.

| Vertical / workstream | Share of project pool | Share of gross proceeds (if 90% pool) | Primary use |
|---|---:|---:|---|
| MEX DataIX | 22.22% | 20.00% | Modular compute, GPU/HPC, racks, network, storage and facility |
| MEX Thermal | 20.00% | 18.00% | TIAC, climate chamber, liquid cooling and thermal integration |
| MEX Power | 15.56% | 14.00% | UGEE1000BR engineering/integration, BESS, PCS, EMS and electrical protection |
| MEX Chiller / thermal recovery | 13.33% | 12.00% | Absorption chiller engineering, localization and manufacturing readiness |
| MEX Engineering | 8.89% | 8.00% | ParametrIX, HIX, VUC, OIX, TURBIX, CAD/CAE/CAM and digital thread |
| MEX Industrial | 5.56% | 5.00% | PIT/IPT prototyping, tooling, quality, inspection and supplier industrialization |
| PIT / independent testing | 3.33% | 3.00% | Laboratory access, materials, EMC, metrology and validation |
| Integration / logistics / commissioning | 11.11% | 10.00% | Programme integration, transport, installation, FAT/SAT and contingency |
| **Total project pool** | **100%** | **90.00%** | |
| Parent MEX corporate allocation ceiling (hypothesis) | — | **10.00%** | Corporate development and management, subject to approval |

The split between absorption chiller and broader thermal work must be reconciled in the detailed WBS to avoid duplicated scope or budget. MEX Thermal may own the customer proposition while a separate product P&L tracks the chiller.

## 3. CAPEX model — build-up, not a quote

No supplier quote or approved engineering baseline currently supports a reliable BRL total. Therefore CAPEX is recorded as **TBD / UNVERIFIED**, not replaced with invented point estimates.

| Vertical | CAPEX work packages | Required evidence before budget approval |
|---|---|---|
| DataIX | Site, civil/container, electrical intake, switchgear, UPS, DC distribution, racks, GPUs/servers, storage, network, fire/security, cooling/CDUs, commissioning | IT MW, rack count/density, redundancy, PUE target, site utilities, customer workload, vendor quotes, lead times |
| Thermal / TIAC | Climate chamber, TIAC prototype/product, compressors/heat exchangers, pumps, controls, instrumentation, tooling, test infrastructure | URS, 45/50 °C test envelope, ISO reference conditions, test method, Mecalor quote, performance map, local manufacturing plan |
| Power | UGEE1000BR package, fuel handling, exhaust/heat recovery, generator auxiliaries, switchgear, protection, BESS, PCS, EMS, grid interface | OEM datasheet and scope, net output, fuel rate/LHV, exhaust flow/temp/backpressure, permits, interconnection study, EPC quote |
| Absorption chiller | Chiller package, heat exchangers, pumps, cooling tower/dry cooler, water treatment, controls, piping, installation | Broad performance curves, heat-source envelope, chilled-water duty, heat rejection, water balance, local-content and licence terms |
| Engineering | Software engineering, compute, licensed software, adapters, PLM/CAD/CAE/CAM integration, cybersecurity, test automation | Product requirements, software BOM, licensing, engineering estimates, security and acceptance tests |
| Industrial | Factory/site adaptation, tooling, CNC/fixtures, assembly, metrology, NDT, QA systems, spare parts | Make/buy study, supplier audit, capacity, quality plan, tooling quotations, industrialization yield |
| PIT/IPT | Lab hours, specimen manufacture, test campaigns, metrology, specialist engineering | Written scope, price, agenda, IP/confidentiality, access rights and report deliverables |

CAPEX formula per package: quantity × quoted unit price + freight + taxes/duties + installation + engineering + commissioning + owner costs + approved contingency. Record quote date, currency, validity, exclusions, escalation, payment terms, warranty and FX exposure.

Contingency must be risk-based by estimate maturity; do not apply one arbitrary percentage across all packages. Distinguish initial CAPEX, replacement CAPEX, maintenance CAPEX and working capital.

## 4. OPEX model — monthly and annual run-rate

| Vertical | Fixed OPEX | Variable OPEX / principal drivers |
|---|---|---|
| DataIX | Operations staff, support, software, insurance, rent, security, connectivity base fees | Electricity (kWh and demand), water, cooling consumables, hardware maintenance, GPU refresh, network transit |
| Thermal / TIAC | Engineering, service team, calibration, warranty reserve, facility overhead | Components, refrigerant/consumables, electricity, field service, logistics, warranty claims |
| Power | Operators, inspections, permits, insurance, scheduled maintenance | Ethanol/fuel, lubricants, consumables, start/stop cycles, overhaul reserve, emissions controls |
| Chiller | Service, controls support, inspections, insurance | Heat-source energy/opportunity cost, pumps, cooling-water treatment, heat rejection, maintenance |
| Engineering | Product/software team, cloud/dev infrastructure, licences, cybersecurity | Usage-based cloud, test compute, third-party APIs, support load, deployment and customer-specific integration |
| Industrial | Plant/facility, supervisors, quality, safety, depreciation | Materials, energy, scrap/rework, tooling wear, outsourced processes, freight |
| Corporate holding | Board, finance, legal, audit, investor relations, insurance, governance | Transaction costs, due diligence, fundraising and listing preparation |

OPEX must be reported both by legal entity and by product/service P&L. Shared services use documented allocation drivers (headcount, usage, floor area, transaction volume or metered consumption), not arbitrary percentages.

## 5. Revenue model and unit economics

Revenue is recognized only where MEX or a subsidiary has the contractual role and performance obligation. Model each stream independently:
- DataIX: reserved GPU-month, GPU-hour, HPC/CAE project, rack/kW-month, managed cloud and SLA.
- Thermal: TIAC equipment sale/lease, chamber test campaign, cooling-as-a-service, maintenance and retrofit.
- Power: generation equipment sale/integration, energy service or availability contract, BESS integration and O&M.
- Chiller: equipment sale, EPC/integration, service and performance contract.
- Engineering: software subscription/licence, engineering project, integration, support and validated workflow.
- Industrial: manufacturing margin, assembly, inspection, repair and spare parts.

For every product, record signed backlog, probability-weighted pipeline separately, ASP, volume, utilization, warranty, returns, SLA penalties, collection terms and customer concentration. Letters of intent are not booked revenue.

## 6. ROI, payback and investment metrics

Use project-level unlevered cash flow and equity-level cash flow separately.

- Gross margin = revenue − direct cost of goods/services.
- EBITDA = revenue − cash operating expenses (before D&A, interest and tax).
- EBITDA margin = EBITDA / revenue.
- Project ROI (simple) = cumulative net operating benefit / invested CAPEX; disclose period and cash-flow convention.
- Payback = first period in which cumulative project free cash flow becomes non-negative.
- NPV = sum of discounted free cash flows less initial investment.
- Project IRR = discount rate that makes project NPV equal to zero.
- Equity IRR = IRR of shareholder contributions and distributions after financing, tax and debt service.
- DSCR = cash flow available for debt service / scheduled principal and interest.
- ROIC = NOPAT / average invested capital.

Do not publish an ROI or IRR until customer price/volume, utilization, power/fuel tariffs, financing, tax, replacement cycles, working capital and commissioning date are sourced. Base/upside/downside cases must include sensitivities for delay, FX, energy, fuel, PUE, utilization, hardware refresh, yield, warranty and interest rates.

## 7. Valuation methodology by vertical

**No defensible numeric valuation is established in this revision.** The verticals are programme workstreams, not separately valued operating companies with audited standalone financials. CAPEX allocation is not valuation; money raised is not enterprise value; and a target market capitalization is not proof of intrinsic value.

| Vertical | Preferred valuation method once evidence exists | Minimum inputs |
|---|---|---|
| MEX DataIX | DCF / EV-EBITDA cross-check; contracted capacity and utilization build-up | Operating MW, utilization, contracted revenue, PUE, energy cost, EBITDA, maintenance CAPEX, debt |
| MEX Thermal / TIAC | DCF and EV/EBITDA; product-company revenue/margin and installed-base/service annuity | Qualified product, quote-backed BOM, production capacity, orders, gross margin, warranty |
| MEX Power | DCF / project finance; asset-level valuation and contracted cash flows | Net MW, availability, fuel cost, dispatch/offtake, permits, O&M, overhaul reserve, debt |
| MEX Chiller | DCF / EV/EBITDA; equipment backlog plus recurring service | COP/performance maps, installed base, orders, local manufacturing economics, service margin |
| MEX Engineering | DCF and revenue/ARR multiples only with recurring software revenue; cost-to-recreate as a cross-check | Paying customers, ARR, churn, gross margin, IP ownership, R&D cost, support cost |
| MEX Industrial | Asset-based floor plus DCF / EV-EBITDA when profitable | Owned plant/tooling, utilization, yield, backlog, contribution margin, maintenance CAPEX |
| MEX Frontier | Risk-adjusted NPV / milestone valuation; do not apply mature-tech multiples to pre-revenue research | TRL, patents/IP rights, funded milestones, grants, partner commitments, technical milestones |

For the parent holding, use sum-of-the-parts:
**Equity value = Σ (ownership % × subsidiary equity value) + parent standalone assets − parent liabilities − holding-company costs / appropriate adjustments.**
**Enterprise value = equity value + interest-bearing debt + lease liabilities − cash and cash equivalents.**
Eliminate intercompany revenue, debt, dividends and duplicated IP/value in consolidation. Apply minority-interest, illiquidity, execution, customer concentration and holding-company discounts only with a documented rationale.

Valuation stages:
1. Pre-seed / pre-revenue: negotiated financing price based on milestones, IP, team, market evidence and dilution; label as transaction price, not independent fair value.
2. Pilot / first contracts: risk-adjusted DCF, asset replacement cost and comparable transactions where genuinely comparable.
3. Operating scale: DCF plus EV/EBITDA or sector-specific operating metrics, supported by audited statements.
4. Public market: market capitalization is share price × shares outstanding; it can diverge materially from intrinsic value and is not a guaranteed financing amount.

## 8. Investor universe and financing fit

Potential investor categories, not confirmed interested parties:
- Strategic industrial investors: thermal management, turbine/generation, electrical equipment, data-centre integrators and engineering software.
- Infrastructure and energy funds: contracted data-centre, distributed generation, BESS and thermal infrastructure.
- Private equity / growth capital: industrialization, recurring service revenue and consolidation.
- Venture capital / corporate venture: ParametrIX, engineering software, AI/HPC orchestration and Frontier R&D.
- Development finance and innovation funding: FINEP, BNDES, FAPESP, EMBRAPII, SENAI and eligible programmes; eligibility and calls must be checked at application time.
- Project finance lenders: only after permits, EPC scope, offtake/customer contracts, security package and bankable cash flows.
- Family offices and qualified investors: holding seed capital, bridge rounds or project SPVs.

Investor funnel and evidence: teaser → NDA → data room → management presentation → non-binding indication → due diligence → binding term sheet → definitive documents → closing. Track source, amount, instrument, valuation basis, dilution, use of proceeds, conditions precedent and conflicts.

## 9. OTC Markets (United States) and B3 (Brazil)

### OTC Markets

Do not market the plan as a new “OTC Pink” listing. OTC Markets replaced the former Pink Current tier with **OTCID on 1 July 2025**; Pink Limited remains a distinct market tier. OTCID requires baseline ongoing disclosure and management certification. OTCQX and OTCQB have additional eligibility, governance, public-float and quotation requirements. Exact eligibility must be confirmed with U.S. securities counsel, OTC Markets and a sponsoring broker-dealer before any public statement.

An OTC quotation is not the same as a national exchange IPO and does not itself create liquidity, valuation or committed capital. A Brazilian issuer must assess SEC registration/exemptions, foreign issuer reporting, audited financial statements, transfer agent, market maker, ADR/depositary structure if applicable, U.S. tax and cross-border legal requirements. Do not use Pink Limited as the fundraising strategy merely because entry may appear easier.

### B3 / CVM

Near-term path: private capital and project/SPV financing while the group builds audited accounts, contracts and governance. Evaluate the B3/CVM Regime FÁCIL if the issuer meets the current annual gross revenue ceiling and all applicable requirements. B3 describes FÁCIL as intended for companies with annual gross revenue up to R$500 million and allows access to equity and debt offerings with proportionate obligations. Novo Mercado is a later-stage option with enhanced governance and share/free-float rules.

A public offer/listing requires specialist Brazilian securities counsel, independent audit, issuer registration/appropriate exemptions, disclosure controls, board committees and a credible equity story. Listing the parent is the default; separate subsidiary listings should be considered only if each has independent scale, governance, audited financials and a clear reason to separate.

## 10. Recommended capital-market sequence

| Stage | Financing route | Gate to proceed |
|---|---|---|
| 0 — Formation | Founder capital, strategic angels, partner co-development, grants | Incorporation, IP ownership, board, budget and use-of-proceeds policy |
| 1 — De-risking | Private equity/convertible instruments, strategic investment, grant co-funding | Vendor data, engineering baseline, pilot customer, test plan and capex quotes |
| 2 — First assets | Project finance, equipment finance, customer prepayments, SPE equity | Permits, EPC, offtake/service contracts, insurance and bankable cash flow |
| 3 — Scale | Growth equity, infrastructure funds, debentures/other debt as suitable | Audited accounts, recurring EBITDA, asset performance, risk controls |
| 4 — Public market | Assess B3 FÁCIL / eligible OTC Markets tier; later B3 Novo Mercado or U.S. exchange strategy | Legal eligibility, audited statements, governance, float, investor demand and cost-benefit analysis |

## 11. Investment committee gates

- G0: legal structure, beneficial ownership, IP chain of title, tax and regulatory perimeter.
- G1: customer demand, signed pilot/LOI classification, site/utility feasibility and supplier diligence.
- G2: quote-backed CAPEX, operating model, contingency, schedule and independent technical challenge.
- G3: base/downside cash flows, NPV/IRR/DSCR, financing terms and risk-adjusted return.
- G4: construction/FAT/SAT acceptance, insurance, commissioning and operational readiness.
- G5: audited reporting, covenant compliance, portfolio review and next capital tranche.
- G6: capital-market readiness assessment by counsel, auditor, underwriter/broker and board.

## 12. Data required to release a numeric valuation

1. Latest management accounts and bank/cash/debt balances by legal entity.
2. Share register, cap table, options, convertibles and beneficial owners.
3. Supplier quotes and scope matrices for Mecalor, AERO CONCEPTS, Broad Brasil, DataIX and BESS.
4. Site, grid, fuel, water, connectivity and permitting studies.
5. Customer contracts, paid pilots, signed backlog, pricing and service-level obligations.
6. Five-year integrated financial model with monthly build for first 24 months.
7. Tax, depreciation, working capital, financing, FX, insurance and replacement CAPEX.
8. IP register, licence terms, partner agreements and related-party contracts.
9. Audited or independently reviewed financial statements and valuation report where required.

## 13. Source and status discipline

- B3 segment and Regime FÁCIL information: https://b3.com.br/main.jsp?doui_processActionId=setLocaleProcessAction&locale=pt_BR&lumA=1&lumII=8A80CB81633FBF0B01633FED919D2184&lumPageId=8A6A8E1C4ECF7568014ED13405086F2F
- CVM Resolution 80 (issuer registration and periodic/event disclosures): https://conteudo.cvm.gov.br/legislacao/resolucoes/resol080.html
- OTC Markets tier and disclosure rules must be rechecked against current OTC Markets materials and U.S. securities counsel before application.
- Market evidence and legal rules are time-sensitive; the board pack must retain source date and version.

**Status summary:** portfolio structure = PROPOSED; capital split = MANAGEMENT HYPOTHESIS; numeric CAPEX = UNVERIFIED; numeric OPEX = UNVERIFIED; ROI/IRR = NOT CALCULATED; subsidiary valuations = NOT ESTABLISHED; OTC/B3 eligibility = NOT ASSESSED; investor commitments = NONE VERIFIED.
