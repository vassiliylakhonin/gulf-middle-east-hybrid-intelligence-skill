# Currency watch — Gulf + Middle East

An **active reminder** of fast-moving topics in the region that any source-backed memo should re-verify against current primary sources before relying on. This is **not** a database of current facts. The skill does not retrieve sources. Treat entries below as the list of *what to check now*, not as confirmed status.

**Topic catalogue reviewed:** 2026-12-05
**Primary-source status:** two further topics partly re-checked on 2026-12-05 (OPEC+ posture, MENAFATF / FATF; see each entry); four topics re-checked against live primary sources on 2026-11-10 (OFAC Iran designations and General Licenses; Red Sea / Bab-el-Mandeb; Hormuz; dark-fleet / STS) - see each topic's `Last reviewed`. All other topic claims remain unverified except the UK list migration documented below.
**Previous catalogue review:** 2026-09-30
**Staleness rule:** any entry older than **90 days** must be re-verified before use. A stale watch list is worse than no watch list — it looks current while being wrong.

---

## UK source migration

The OFSI Consolidated List stopped receiving updates on 2026-01-28. Use the
[UK Sanctions List](https://www.gov.uk/government/publications/the-uk-sanctions-list)
for current designations, and OFSI guidance for financial-sanctions interpretation.
The [official migration notice](https://www.gov.uk/guidance/moving-to-a-single-list-for-uk-sanctions-designations-28-january-2026)
was checked on 2026-09-30. This confirms the source migration only; no entity status
or other topic in this catalogue has been re-verified.

## How to use this file

1. Before writing a `live-source-backed` or `user-provided sources` memo, scan the topics below to see which ones touch the memo's scope.
2. For each touched topic, **re-verify against current primary sources** (per `docs/source-guide.md` source classes and freshness horizons).
3. If verification is not performed in the current session, label every claim derived from that topic with `[verify]` and retain `user-provided sources` or `illustrative source packet` when they describe the input; otherwise use `reasoning-only`. `mixed` is a legacy transport value, not a memo evidence mode.
4. Update `Topic catalogue reviewed` for catalogue maintenance. Update a topic's `Last reviewed` only after its primary-source checks; do not re-date unverified topics.

## How to maintain this file

- Add a topic when it becomes a recurring source of factual drift in memos.
- Remove a topic when it has stabilized (no material change for at least two horizons) or when it has resolved.
- Do **not** record specific designations, dates, vessel IMO numbers, prices, or numerical facts in this file. Those belong in memos with citation. This file records **what to watch**, not **what is currently true**.

---

## Iran sanctions and secondary-sanctions exposure

### Topic: OFAC Iran SDN evolution and General License changes
- **Why it matters:** Touches almost every Gulf banking, energy, shipping, and trade memo. Secondary-sanctions risk is the dominant exposure driver for Western counterparties with any Iran or Iran-adjacent activity.
- **What to re-verify:** Current SDN status of named counterparties; current vessel-list status of named ships; recent OFAC enforcement actions involving Iran; General Licenses and FAQs affecting Iran energy / financial sectors; Determinations under EO 13902 or successor authorities.
- **Where to verify:** OFAC SDN search; OFAC vessel list; OFAC recent actions; OFAC General Licenses, FAQs, and Alerts; State / Treasury joint statements.
- **Freshness horizon for derived claims:** 30 days, and always at point of operational decision.
- **Last reviewed:** 2026-11-10 - routing verified against primary sources. OFAC Recent Actions is live and publishing Iran-related designations, listing updates, and General License changes at high cadence (several actions in Oct-Nov 2026); SDN search and the Iran sanctions program page confirmed live. No designations, General License contents, or action details are recorded here; retrieve them from OFAC at point of use.

### Topic: EU and UK Iran sanctions divergence
- **Why it matters:** EU and UK regimes diverge from US on specific Iran designations and on the scope of sectoral measures. Memos for users with multi-jurisdictional exposure must not assume convergence.
- **What to re-verify:** Current EU consolidated list status; latest UK OFSI Iran designations; sectoral scope of EU Council decisions affecting Iran energy or finance.
- **Where to verify:** EU consolidated sanctions list; UK Sanctions List and Iran-specific guidance.
- **Freshness horizon for derived claims:** 30 days.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

### Topic: IRGC and IRGC-affiliated entity scope
- **Why it matters:** IRGC FTO status, affiliated-entity designations, and front-company turnover create constant secondary-sanctions exposure. Memos must distinguish Iran-state, IRGC-affiliated, and Iran-private commercial actors throughout.
- **What to re-verify:** Recent IRGC-affiliated designations; recent enforcement actions naming IRGC fronts; State Department designations.
- **Where to verify:** OFAC recent actions filtered for IRGC; State Department designations; credible secondary reporting cross-checked against primaries.
- **Freshness horizon for derived claims:** 30 days for specific entity claims.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

### Topic: US-Iran negotiation status and nuclear file
- **Why it matters:** Affects sanctions-relief expectations, snapback risk, and Gulf-state political alignment. High volatility, low predictability. Overconfident forecasting on this file is explicitly listed as an anti-pattern in `AGENTS.md`.
- **What to re-verify:** Official statements (State, Treasury, EU, IAEA, Iran MFA); IAEA Board of Governors outputs; specific named-deal status.
- **Where to verify:** Official communiqué texts; IAEA reports; credible reporting cross-checked.
- **Freshness horizon for derived claims:** 1 month; treat any claim about negotiation status as **time-sensitive** and explicitly time-stamped.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

## Maritime chokepoints and shipping risk

### Topic: Houthi attacks and Bab-el-Mandeb / Red Sea security
- **Why it matters:** Attack frequency, target patterns (commercial vs naval; flag-state correlation), and convoy / re-routing posture affect shipping rates, insurance, and route choice. Snapshot claims age within weeks.
- **What to re-verify:** Recent UKMTO incident reports and JMIC advisory updates; MSCIO (EUNAVFOR) reporting; current naval-mission posture (mission names and mandates shifted during 2026 - verify the current mix, not the label); insurance market premia patterns for Red Sea transits.
- **Where to verify:** UKMTO; JMIC advisory updates; MSCIO; flag-state advisories; credible shipping-trade press cross-checked.
- **Freshness horizon for derived claims:** 1 month for operational claims; 3 months for structural.
- **Last reviewed:** 2026-11-10 - routing verified against primary sources. UKMTO incident reporting is live, and JMIC publishes numbered advisory updates with regional threat-level assessments and weekly transit comparisons (weekly cadence observed). Posture is volatile: re-check the current advisory at point of use. Incident details belong in memos with citation, not here.

### Topic: Hormuz incident pattern and Iranian seizure activity
- **Why it matters:** Iranian seizures of tankers, regional naval posture changes, and US-Iran maritime incidents affect insurance and routing for any Hormuz transit.
- **What to re-verify:** Recent named seizure incidents; CENTCOM and IRGC Navy posture statements; Hormuz transit advisories.
- **Where to verify:** UKMTO; JMIC advisory updates (including weekly transit comparisons); CENTCOM releases; credible reporting cross-checked.
- **Freshness horizon for derived claims:** 3 months.
- **Last reviewed:** 2026-11-10 - routing verified against primary sources. UKMTO and JMIC reporting confirm an active incident pattern in the Strait of Hormuz with transits materially below normal as of the check date; treat posture as volatile and re-check the latest JMIC update at point of use. Specific incidents, counts, and transit numbers belong in memos with citation, not here.

### Topic: AIS/GNSS spoofing as a leading chokepoint indicator
- **Why it matters:** The first large-scale measurement of maritime GPS spoofing (arXiv:2609.37676; AIS data from over 367,000 vessels, late November 2024 to early February 2025) found persistent spoofing in the Strait of Hormuz over a year before the 2026 Iran war brought transits to a near-standstill, and the Red Sea spoofing behind the MSC Antonia grounding running months before the incident. Spoofing can therefore precede visible chokepoint escalation, and while it runs, every AIS-derived transit count or dark-fleet position claim a memo makes is degraded.
- **What to re-verify:** Whether spoofing or GPS interference is currently reported in the Gulf, the Hormuz approaches, Bab el-Mandeb, or the Red Sea; whether any AIS-derived figure a memo relies on comes from a period or area with reported interference; follow-up measurements to the 2026 study.
- **Where to verify:** UKMTO and JMIC advisories; IMO reporting; maritime-risk provider advisories; published measurement studies and their follow-ups. This skill holds no AIS data and cannot run detection itself.
- **Freshness horizon for derived claims:** 90 days, and always re-check before relying on AIS-derived figures.
- **Last reviewed:** Not yet verified - topic added 2026-11-22 from a single preprint (arXiv:2609.37676). The study is a measurement method with a fixed 2024-2025 window, not a current-status claim; current spoofing status in the named waters has not been verified.

### Topic: Dark-fleet and STS transfer patterns
- **Why it matters:** Sanctioned-crude flows, vessel-identity manipulation, and ship-to-ship transfer patterns shift continuously. Specific vessel claims age within weeks. Note: detection of dark-fleet activity is explicitly outside this skill's claimed capabilities (see `AGENTS.md`).
- **What to re-verify:** Specific vessel status in OFAC list; AIS gaps and re-flagging events from competent providers; sector enforcement actions naming vessels.
- **Where to verify:** OFAC vessel list and recent actions; OFAC Alerts (a standing alert on Iranian shadow-fleet false-flag evasion, published Nov 2026, is now a routing source for evasion-pattern framing); IMO GISIS; AIS providers (Kpler, Vortexa, Lloyd's List Intelligence, MarineTraffic); enforcement-action announcements.
- **Freshness horizon for derived claims:** 1 month; treat as time-sensitive for any vessel-level claim.
- **Last reviewed:** 2026-11-10 - routing verified against primary sources. OFAC continues vessel- and registry-level actions against Iranian shadow-fleet networks at high cadence. AIS-provider checks are still required for any vessel-level claim and were not performed in this pass.

## GCC banking, finance, and sovereign-wealth

### Topic: Correspondent banking posture toward GCC banks with Iran-adjacency exposure
- **Why it matters:** USD clearing access for GCC respondents with documented or suspected Iran-flow exposure shifts with each major US enforcement action and with shifts in correspondent appetite. Iraq banking sector is particularly volatile here.
- **What to re-verify:** Recent enforcement actions against correspondents serving the region; named-bank-level correspondent posture changes; CBI and CBI-adjacent central-bank statements.
- **Where to verify:** OFAC and DOJ enforcement actions; central bank communiqués (CBI, SAMA, CBUAE, QCB, CBK, CBB, CBO); credible secondary reporting cross-checked.
- **Freshness horizon for derived claims:** 6 months structural; immediately for any named-bank claim.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

### Topic: Iraq banking-sector reform and CBI dollar-auction structure
- **Why it matters:** CBI dollar-auction restrictions, named-bank suspensions, and FATF-driven AML reforms reshape Iraq financial-system risk. Volatile file.
- **What to re-verify:** Recent CBI statements on bank suspensions and auction structure; FATF / MENAFATF Iraq follow-ups; US Treasury actions affecting Iraqi banks.
- **Where to verify:** CBI press releases; FATF country page; OFAC; credible secondary cross-checked.
- **Freshness horizon for derived claims:** 3 months.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

### Topic: Sovereign-wealth deployment posture (PIF, ADIA, Mubadala, QIA, KIA)
- **Why it matters:** Mandates, leverage on portfolio companies, and political alignment with US/EU/China shift with regional priorities and ruling-family dynamics. Specific deal claims age fast.
- **What to re-verify:** Recent annual reports and disclosures where available; specific named-deal announcements; political-context shifts.
- **Where to verify:** SWF official disclosures; portfolio company announcements; credible financial reporting cross-checked.
- **Freshness horizon for derived claims:** 6 months structural; 1 month for specific deals.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

### Topic: MENAFATF country status and AML posture
- **Why it matters:** Mutual evaluation outcomes, follow-ups, and rating changes affect EDD requirements and correspondent posture toward in-scope jurisdictions.
- **What to re-verify:** Latest MENAFATF plenary statements; specific country MER / follow-up status; FATF public statements.
- **Where to verify:** MENAFATF reports and statements; FATF country pages.
- **Freshness horizon for derived claims:** 3 months follow-ups, 12 months MER findings.
- **Last reviewed:** 2026-12-05, partial. Read the FATF October 2026 plenary outcomes page (fatf-gafi.org, primary) and the WAM report on the 43rd MENAFATF plenary of 2026-11-26 (state news agency). Country-level ratings, grey-list status of individual Gulf and MENA jurisdictions and MENAFATF mutual-evaluation follow-ups were **not** checked; label derived claims `[verify]`.

## Energy markets and OPEC+

### Topic: OPEC+ production posture and Saudi-led coordination
- **Why it matters:** Production decisions, quota changes, and KSA / UAE / Russia coordination affect price expectations and Gulf state fiscal balance. Volatile file.
- **What to re-verify:** Latest OPEC and OPEC+ communiqués; MOMR; specific country quota changes; sector reporting cross-checked.
- **Where to verify:** OPEC and OPEC+ statements; MOMR; IEA OMR; credible secondary cross-checked.
- **Freshness horizon for derived claims:** 1 month for production decisions; 3 months for structural framing.
- **Last reviewed:** 2026-12-05, partial. Read the OPEC press release on the 2026-11-29 meeting of seven OPEC+ countries (opec.org, primary). Quota levels, MOMR and individual country compliance were **not** checked; label derived production claims `[verify]`.

### Topic: Iran crude export volumes and destination patterns
- **Why it matters:** Sanctioned-crude flows, destination concentration (China dominance), and STS-laundering patterns affect enforcement and secondary-sanctions exposure analysis.
- **What to re-verify:** Specific volume estimates from competent providers (Kpler, Vortexa); IEA OMR mentions; US Treasury enforcement actions naming specific flow patterns.
- **Where to verify:** Paid AIS / flow-data providers; IEA OMR; OFAC enforcement actions.
- **Freshness horizon for derived claims:** 3 months for structural patterns; 1 month for volume claims.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

### Topic: LNG and gas export developments (Qatar, UAE, Israel-Mediterranean)
- **Why it matters:** Project sanctions, capacity expansions, and offtake structures affect medium-term energy procurement and counterparty-risk analysis.
- **What to re-verify:** Project-level announcements; specific offtake-deal disclosures; ministry-of-energy publications.
- **Where to verify:** Operator and ministry publications; IEA / IGU reports.
- **Freshness horizon for derived claims:** 6 months.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

## Regional security and political alignment

### Topic: Israel-Gulf normalization and Abraham Accords trajectory
- **Why it matters:** Normalization steps, deal pauses, and regional alignment affect business risk and reputational risk for Western counterparties with Gulf and Israeli relationships.
- **What to re-verify:** Latest official statements; specific named-deal status; sector developments in defense, tech, and energy crossings.
- **Where to verify:** Official communiqués; credible reporting cross-checked.
- **Freshness horizon for derived claims:** 3 months.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

### Topic: Iranian proxy network activity (Hezbollah, Iraqi militias, Houthis)
- **Why it matters:** Affects sanctions-screening scope, country-risk premia, and specific transit-route risk. Highly dynamic.
- **What to re-verify:** Recent OFAC and Treasury designations naming proxy-network entities; specific incident reporting; sector enforcement actions.
- **Where to verify:** OFAC recent actions; Treasury press releases; credible reporting cross-checked.
- **Freshness horizon for derived claims:** 3 months for structural; 1 month for specific incidents.
- **Last reviewed:** [unverified] - topic added 2026-05-15; not re-checked in the 2026-11-10 pass. Re-verify against primary sources before deriving claims.

---

## What this file is not

- Not a database of current sanctions designations, vessel IMO numbers, prices, throughput numbers, or designation dates. Those belong in memos with citation.
- Not a substitute for `docs/source-guide.md`, which classifies source tiers and lists freshness horizons by claim type.
- Not legal, sanctions, AML, vessel-screening, or operational advice. The skill does not perform sanctions screening, vessel screening, or live retrieval by itself.
