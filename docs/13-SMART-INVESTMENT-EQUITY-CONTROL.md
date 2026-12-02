# MEX Energia | Smart Investment Agreement, Equity Control & Dilution Policy

> **GOS3** — Owner: MEX Energia Board / Legal & Finance (appointments pending) | Version: 1.0.0-draft | Date: 2026-12-02 | Status: DRAFT — legal and tax review required.
> Artifact: `docs/13-SMART-INVESTMENT-EQUITY-CONTROL.md` | Consumers: board, founders, incoming startups, investors, subsidiaries, auditors, legal counsel.
> Dependencies: incorporation documents, cap tables, valuation, IP chain of title, investment term sheet, shareholders' agreement, tax and securities opinions.
> Gate: no investment closing, token issuance, transfer restriction or corporate control change until definitive documents are signed and legally registered.

## 1. Executive answer — what is the correct percentage?

**Use 90% MEX / 10% founders-team as the proposed target cap table for a MEX-funded controlled spin-out/startup vertical, not as a universal rule for every ecosystem partner.** Preserve the distinction:

- **90% of net investment proceeds** is the proposed project-capital allocation policy (the project pool), not equity ownership.
- **Up to 10% of proceeds** is a proposed parent-company budget ceiling for disclosed corporate development, integration and programme management; it is not an automatic fee, commission or profit.
- **51% + one voting share** is the simple majority-control reference point when all shares carry equal voting rights and the denominator is the entire voting share capital. It is not a universal legal guarantee: bylaws, share classes, vetoes, quorums, shareholder agreements and applicable law can alter practical control.
- **Recommended target for a MEX-created or MEX-funded controlled startup:** MEX Energia Holding (or its designated controlled vehicle) targets **90% of economic equity and voting rights**, with **10% reserved for founders/team** subject to vesting, milestones and leaver rules. This is a proposed negotiating baseline, not an automatic entitlement or legal rule. The percentage must be supported by independent valuation, documented IP contributions, cash/assets invested and founder services.
- **Alternative for external strategic startups/JVs:** negotiate 51%–67% or minority positions where the founders/industrial partner contribute substantial pre-existing IP, customers, assets or capital. A 90% acquisition is appropriate only if price and rights are agreed and the seller/partner retains adequate contractual protections.
- **90% ownership** is appropriate only where MEX intentionally acquires near-total economic ownership and the founders/partner retain a small minority; it is not the default for an ecosystem startup because it may impair founder incentives, partner participation and future financing.

For a subsidiary with a single class of equal voting shares, 90% provides clear majority control but does not remove minority rights or statutory approval requirements. For strategic JVs, 51/49 or 50/50 may be more appropriate, with reserved matters and deadlock mechanisms documented.

## 2. Corporate structure

```text
MEX Energia S.A. — Parent / ecosystem controller
  ├── MEX DataIX Ltda./S.A. — compute & data-centre services
  ├── MEX Thermal Ltda./S.A. — TIAC, climate chamber & cooling
  ├── MEX Power Ltda./S.A. — generation, BESS & EMS
  ├── MEX Chiller Ltda./S.A. — absorption chiller
  ├── MEX Engineering Ltda./S.A. — ParametrIX / HIX / VUC / OIX / TURBIX
  ├── MEX Industrial Ltda./S.A. — manufacturing & industrialization
  └── SPEs — project-specific assets, debt and customer contracts
```

This is a proposed structure, not a statement that these legal entities already exist. Select Ltda. or S.A. per company based on investor rights, governance, tax, transfer and financing requirements. Avoid creating entities without an operational, regulatory, financing or risk-segregation purpose.

## 3. Startup entry model

A startup enters the ecosystem through one of four routes; the instrument must match the substance:

1. **Equity subscription:** investor contributes cash/assets and receives newly issued shares; calculate pre-money/post-money valuation and dilution.
2. **Secondary share purchase:** MEX buys existing founder/investor shares; proceeds go to selling holders, not the company.
3. **Convertible instrument:** loan/convertible note or other lawful instrument converts under a defined cap/discount/qualified financing event; legal/tax review required.
4. **Commercial/technology partnership:** revenue share, licence, distribution, co-development or preferred supplier contract without equity transfer.

Do not call a commercial partnership an equity investment. Do not issue a token as a substitute for legally valid share issuance or shareholder registration.

## 4. Dilution math — mandatory cap-table method

For a cash subscription:

- Pre-money equity value = negotiated value immediately before investment.
- New money = cash actually subscribed.
- Post-money equity value = pre-money + new money (simplified; adjust for debt, convertibles, options and transaction terms).
- Investor post-money ownership = new money / post-money equity value.
- Existing holders' post-money ownership = their pre-money percentage × pre-money / post-money.

Illustration only: if pre-money value is R$ 9 million and a new investor subscribes R$ 1 million, post-money is R$ 10 million; investor receives 10%, existing holders collectively retain 90%. This example does not imply MEX's current valuation.

**Do not confuse “90% of existing holders after dilution” with “MEX owns 90%”.** If MEX currently owns 60% before this financing, after a 10% new-money round its ownership becomes 54%, not 90%.

Every financing must include a fully diluted cap table before and after closing, showing shares/options/convertibles, voting rights, economic rights, vesting, anti-dilution, pre-emption, reserved pool and control thresholds.

## 5. Recommended MEX policy by investment case

| Case | Starting governance target | Conditions |
|---|---:|---|
| Wholly funded MEX spin-out / internal product | **90% MEX / 10% founders-team** | MEX funds core CAPEX, owns/controls core IP and carries integration risk; founder/team 10% vests against milestones and continued service |
| External startup joining ecosystem | **Case-by-case: 51%–90%** | 90% only for a priced acquisition or MEX-funded spin-out; 51%–67% or minority for strategic partners with material pre-existing contributions |
| Strategic industrial JV | 50/50 or 51/49 | Reserved matters, board composition, deadlock process and exit rights |
| Minority strategic investment | 10%–30% | No control claim; contractual commercial/IP rights and information rights |
| Acquisition / near-wholly-owned subsidiary | 90%–100% | Purchase price/valuation, warranties, earn-out, founder retention and minority treatment documented |

These are negotiation bands for planning, not legal rules or an offer. A 51% voting position does not guarantee unilateral authority over all reserved matters.

## 6. Smart contract design — automate conditions, not corporate law

The smart contract is a **conditional execution and audit layer** for a legally documented investment. It must not independently create or transfer Brazilian corporate equity unless the legal issuance, corporate books/registrar and applicable securities rules recognize that mechanism.

### Required lifecycle

1. **Proposal:** startup identity, beneficial owners, corporate documents, cap table, IP schedule, valuation basis, business plan and use-of-proceeds budget.
2. **Due diligence:** KYC/AML, sanctions, tax, labour, IP, litigation, cybersecurity, regulatory and technical diligence.
3. **Term sheet:** instrument, pre/post-money, amount, share class, voting/economic rights, conditions precedent, dilution model and reserved matters.
4. **Definitive legal documents:** investment/subscription agreement, amended bylaws/articles, shareholders' agreement, IP/licence agreements, founder vesting and service/commercial agreements.
5. **Closing:** funds held/released through regulated banking/escrow arrangements as advised by counsel; corporate approvals and share issuance/registration completed.
6. **Milestone releases:** disbursement only after independently evidenced gates and authorised approvals.
7. **Reporting:** immutable event log with document hashes, timestamp, approver identities, evidence URI, amount, milestone, exceptions and reconciliation to bank and accounting ledger.
8. **Exit/transfer:** permitted transfers, pre-emption, tag/drag, ROFR, lock-up, change of control and dispute handling as specified in definitive agreements.

### Smart-contract state machine

```text
DRAFT
  -> DUE_DILIGENCE
  -> APPROVED_BY_BOARD
  -> LEGAL_DOCUMENTS_SIGNED
  -> CONDITIONS_PRECEDENT_MET
  -> FUNDS_RECEIVED
  -> MILESTONE_RELEASES
  -> ACTIVE_MONITORING
  -> EXIT / DEFAULT / DISPUTE
```

No automated release based solely on an AI assertion. Use a multi-signature approval policy: finance approver + project owner + independent technical/quality approver; board/legal approval for reserved matters. Emergency pause, key rotation, upgrade governance, dispute freeze and recovery procedures are mandatory.

### Minimum data fields

- deal_id, issuer_CNPJ, beneficial_owner_ids (privacy-preserving references), instrument_type
- pre_money_value, subscription_amount, post_money_value, share_class
- pre_close_cap_table_hash, post_close_cap_table_hash, voting_percentage, economic_percentage
- use_of_proceeds_budget_hash, milestone_id, amount_authorised, amount_released
- evidence_hash, evidence_timestamp, evidence_source, approver_roles, approval_signatures
- bank_ledger_reference, accounting_journal_reference, exception_code, dispute_status

Do not publish personal data, confidential contracts, bank details or trade secrets on a public blockchain. Store documents in controlled repositories; anchor hashes and non-sensitive metadata only.

## 7. Governance rights and reserved matters

Shareholders' agreement and bylaws should address:
- board appointment and removal rights, quorum and chair;
- annual budget, business plan and material deviations;
- new equity/debt, guarantees, asset sales, mergers and liquidation;
- related-party transactions and transfer pricing;
- IP assignment/licensing, data access and security;
- appointment of auditor, CFO and responsible technical officers;
- dividend policy and reinvestment;
- founder vesting, good/bad leaver, non-solicitation and confidentiality, subject to enforceability;
- pre-emption, tag-along, drag-along, ROFR and permitted transfers;
- deadlock escalation, mediation/arbitration/courts and emergency relief;
- minority information, inspection and statutory rights.

The parent must not use control to extract value unfairly from subsidiaries. Intercompany services, IP licences, guarantees, procurement and cash pooling need written agreements, arm's-length pricing, accounting and tax treatment.

## 8. Brazilian legal and capital-markets controls

- For a Brazilian S.A., Lei 6.404/1976 art. 118 recognizes shareholders' agreements concerning purchase/sale, pre-emption, voting and control; filing at the company's headquarters is relevant to company observance. The agreement does not exempt controllers from duties and liabilities.
- For Ltda., use the Civil Code, articles of association and an appropriately drafted quotaholders' agreement; do not copy S.A. mechanics without adaptation.
- A token that represents shares, debt or an investment contract may be a security. Substance prevails over label or blockchain technology. Public distribution, intermediation, custody, book-entry and trading may trigger CVM rules and regulated-provider requirements.
- CVM Resolution 249 (13 Oct 2026) creates an experimental DLT pilot. It is not a general permission for real-money public token issuance: the published pilot text states tests are experimental and bars real investors, actual securities in circulation and real-money movement.
- Any public offer, crowdfunding, securitisation or cross-border solicitation requires a transaction-specific Brazilian/U.S. securities opinion before marketing.
- B3 or OTC quotation does not itself validate a smart contract, valuation, liquidity or corporate-control arrangement.

## 9. Big Four-style control framework

| Control domain | Control objective | Evidence / owner |
|---|---|---|
| Governance | Approval authority and conflicts are explicit | Board minutes, delegation matrix / Company Secretary |
| Financial | Capital received equals authorised and recorded capital | Bank statements, GL, reconciliations / CFO |
| Equity | Cap table matches corporate books and legal issuance | Subscription docs, share/quotaholder register / Legal |
| Dilution | Pre/post-money fully diluted model independently checked | Model version, assumptions, review sign-off / CFO |
| Use of proceeds | Disbursements match approved budget and milestones | Invoices, contracts, bank proof, milestone certificate / Project Finance |
| Procurement | Related-party and supplier conflicts controlled | Competitive bids, declarations, approvals / Procurement |
| Technical | Milestones independently accepted | FAT/SAT, test reports, VUC evidence / Engineering |
| Cyber/DLT | Keys, permissions, pause and upgrade are controlled | Threat model, key ceremony, audit report / CISO |
| Compliance | KYC/AML, sanctions, securities and privacy obligations met | Due diligence file and legal opinions / Compliance |
| Reporting | Investor reporting reconciles to accounting and source evidence | Monthly pack, quarterly board pack, audit trail / CFO |

Three lines of defence:
1. First line: startup/subsidiary management owns delivery, budget and evidence.
2. Second line: MEX finance, risk, compliance, security and engineering assurance challenge controls.
3. Third line: independent internal/external audit tests design and operating effectiveness.

## 10. Release gates and failure handling

- G0 — identity and ownership verified.
- G1 — valuation, cap table and instrument approved.
- G2 — legal documents signed and corporate approvals complete.
- G3 — conditions precedent, KYC and bank receipt verified.
- G4 — milestone evidence independently accepted.
- G5 — payment release reconciled to bank, accounting and budget.
- G6 — quarterly controls, dilution and covenant review.
- G7 — exit, default or dispute managed under signed documents.

Failure states: hold funds, stop further releases, notify board/investors, preserve evidence, investigate, cure or terminate according to contracts. Smart contract must not seize shares, penalise a party, or resolve legal disputes without a valid contractual and legal process.

## 11. Required legal/finance deliverables before implementation

1. Group chart and jurisdiction/entity selection.
2. Model investment term sheet and instrument comparison.
3. Fully diluted cap-table workbook with scenario analysis.
4. Shareholders'/quotaholders' agreement and reserved-matters schedule.
5. Subscription/purchase/convertible documents and amended corporate documents.
6. IP assignment/licence and founder vesting documents.
7. Smart-contract threat model, specification, independent code audit and testnet proof.
8. Banking/escrow, accounting and tax treatment memorandum.
9. CVM and cross-border securities legal opinion, where relevant.
10. Board-approved capital allocation and reporting policy.

## 12. Decision requested

Approve **90% MEX / 10% founders-team as the target cap table for MEX-funded controlled spin-outs**, with vesting and milestone conditions. For pre-existing external startups/JVs, negotiate 51%–90% or a minority stake according to valuation and partner contribution. Keep the 90% project-capital allocation / up-to-10% parent budget as a separate cash-use policy; it is not equity. Any exception requires a board paper explaining valuation, dilution, control, minority protections, strategic contribution and exit consequences.

**Status:** proposed policy only; no startup investment, equity percentage, valuation, smart contract deployment, token issuance or legal control transfer has been executed.
