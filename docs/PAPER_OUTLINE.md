# Academic paper outline

## Proposed title
**Evaluating Energy-Aware Decentralised Emergency Communication in Infrastructure-Limited Civilian Simulations**

Proposed researcher: Khayriya Alqaood. Independent academic portfolio study. No affiliation, endorsement, production validation or emergency operational readiness implied.

## Abstract (proposal)

Infrastructure outages can disrupt civilian emergency communications. This research proposes an offline, reproducible virtual experiment to explore how simulated devices exchange fictional urgent and routine messages under resource and connectivity constraints. The model represents emergency responders, medical teams, rescue vehicles, shelters, coordination centres and portable devices in an abstract geography. Policy comparison contrasts direct delivery, bounded store-and-forward and an adaptive priority/energy-aware policy. A deterministic bilingual classifier labels fictional messages with human override and explicit ambiguity. Matched-seed simulations compare success, delay, resource use, urgent messages undelivered and recovery. Findings will be restricted to synthetic system assumptions: neither actual radio behaviour nor life-critical communications effectiveness can be inferred.

## 1. Introduction and national relevance

- The [ITU Guidelines for national emergency telecommunication plans (2020)](https://www.itu.int/pub/D-HDB-EMER-2020/en) emphasize coordinated preparation and communications continuity across disaster-management phases. WASL provides a fictional controlled environment to investigate queueing and continuity questions; it is not a national plan or telecommunications implementation.
- Bahrain's public [National Cyber Security Strategy 2025–2028](https://ncsc.gov.bh/en/national-strategy/bahrain-national-cyber-security-strategy-2025-2028.html) identifies resilience, governance, partnerships, workforce and RDI as priorities. The strategy [summary discusses resilience and incident response](https://www.ncsc.gov.bh/assets/images/National_Cyber_Security_Strategy_Summary_2025_2028_1517a02fac.pdf#page=11). This independent simulator relates conceptually to continuity and research, not official programme alignment, regulatory compliance or CNI testing.
- Research question: What trade-offs arise between message delivery, delay, urgent-priority performance and virtual energy use when conventional infrastructure is disrupted in an abstract civilian communication model?
- Scope: synthetic participants only, no actual wireless networks, real geography, operational procedures, credentials, medical data or live emergency infrastructure.

## 2. Background and literature review

Review peer-reviewed primary studies of delay-tolerant software systems, store-and-forward queueing, adaptive workload prioritization, energy abstraction, simulated mobility and reproducible discrete-time/event simulation. Contrast reliability and acknowledgments as abstract software properties with physical communications performance. Review classification ambiguity and responsible human override. Do not claim research novelty until systematic review and comparison with prior literature.

## 3. Research questions and proposed hypotheses

1. **RQ1:** Under matched synthetic outage and mobility scenarios, how do direct, store-and-forward and adaptive strategies differ in delivery success and delay?
   - H1: store-and-forward can improve delivery when virtual links become temporarily unavailable, possibly at the cost of delay or energy.
2. **RQ2:** What is the relationship between simulated battery/resource constraints, policy, urgent message delivery and ordinary-message delay?
   - H2: adaptive prioritization may improve urgent delivery or energy trade-offs, but may disadvantage low-priority traffic under heavy load.
3. **RQ3:** How does synthetic availability and latency change during and after modeled outages across policies?
   - H3: variable connectivity and resource constraints may interact differently with each policy.
4. **RQ4:** How reliable are deterministic lexical classifications for fictional Arabic and English messages, including ambiguity and negation?
   - H4: performance may vary across language, category and ambiguity, emphasizing human review rather than autonomous triage.

These are proposed, falsifiable expectations; no result is assumed.

## 4. Model, variables and algorithms

- **Model components:** fictional nodes/movement, an abstract bounded grid, finite storage and processing, virtual message queue, unique message identity, delivery and ACK events, duplicate suppression, modeled battery/energy accounting, simulated outage/reconnection.
- **Policy IDs:** direct, store_forward, adaptive. Use the actual simulator's algorithm definitions. No setting or operational recommendation for physical radios, networks, routes, communication range, message transport or field equipment is derived from the model.
- **Scenario IDs:** normal, mobility, outage, battery_constraint, congestion, combined.
- **Factors:** seed, horizon/steps, interval_minutes, number of devices, message_rate, initial virtual battery, virtual processing/storage/range, uncertainty, policy and scenario. Treat values as abstract model units unless explicitly validated, not real coverage or battery ratings.
- **Classification:** deterministic bilingual lexical cues and heuristic uncertainty, categories medical/rescue/resource/safety/routine, priorities critical/high/normal/low, human override with fictional reason. A category is not a clinical assessment; lexical confidence is not a calibrated probability. Human overrides require controlled comparison because they can change experimental outcomes.
- Use the same synthetic device constraints and exogenous events across policies and check that random streams remain matched; if policy decisions consume randomness differently, verify or pre-generate disturbance/message/movement streams. Enforce identical horizons and accounting rules. Record exact implemented assumptions in algorithm docs and exports.

## 5. Evaluation metrics and analytical method

| Metric | Interpret only within simulation |
|---|---|
| Delivery success (%) | Unique delivered messages / generated messages; define pending/dropped and denominator explicitly. |
| Mean and p95 delivery delay (minutes) | Simulated elapsed time among delivered messages; null if no observed deliveries. Not a population latency estimate where failures differ. |
| Urgent undelivered | Count of critical/high or engine-defined urgent generated messages not delivered by horizon; confirm exact urgency mapping in code. |
| Energy used | Abstract software model units consumed, not joules/mAh unless independently calibrated. |
| Availability (%) | Engine-defined connectivity/capability measure; not real RF coverage. |
| Mean outage recovery time (minutes) | Observed model recovery events, null when no observed event; report unresolved/censored cases separately. |
| Delivered / total / dropped / pending | Reconcile message-level accounting with defined final dispositions; report incomplete and unsuccessful outcomes. |
| Duplicate suppression / ACKs | Separate counters, not proof of secure transport or authenticated receipt. |
| Priority/fairness | Report per-priority success/delay and remaining queue. If not computed by app, derive from raw model outputs; do not claim fairness solely from aggregate delivery success. |

Classification sub-study: create balanced, separate fictional test phrases for Arabic and English, including ambiguous, mixed-category, negated, code-switched and routine messages. Pre-register label rules and reviewer agreement; fix the classifier vocabulary before evaluating. Report category/priority confusion matrices, per-class precision/recall, macro F1 and language-specific errors. Report urgent false negatives, challenge-case disagreement, abstention/ambiguity flags, and override counts. Undefined denominators remain undefined. This is not clinical triage or actual emergency severity validation. If classifier metrics are not implemented in the automated experiment, this sub-study is a planned separate research protocol rather than a delivered metric.

### Statistical protocol

- Primary outcomes: delivery success, urgent undelivered, simulated energy, observed delay. Predefine strata/contrasts and direction of improvements; interpret joint trade-offs rather than optimizing one metric silently.
- Use disjoint pilot/debug seeds; final paired comparison at least 30 predeclared seeds per scenario if feasible. Each seed-level run is the independent unit, not individual node/message ticks.
- Preserve every run including unsuccessful ones. Summarize means and variability; use Student-t approximate confidence intervals on independent seed-level means and paired differences, with sample count and assumptions. Report paired raw differences in original metric units. For skewed or bounded outcomes or low samples, add paired bootstrap/permutation sensitivity with explicit method. Correct for multiplicity if formal tests are added. Do not treat tiny demo samples as publishable.
- Delay/recovery statistics among observed successes can be selectively biased. Report delivered count and unresolved/expired counts; use time-to-event censoring methods in an extension for claims about all generated messages or recovery episodes.
- Sensitivity: compare initial virtual battery, storage, processing, modeled connectivity, uncertainty, device count, message rate and scenario intensity where exposed. Vary one factor at a time, then explore interactions. Keep other values, seeds and generation parameters fixed.
- Export seed, policy, scenario, horizon, generator/model version, input config, metrics, and raw event data where available. Preserve source commit/version, Python/runtime and package versions; use separate wall-clock runtime from simulated time. Raw CSV and bilingual reports are experiment artifacts, not official reports.
- Report nonfindings, limitations and alternative explanations. No invented results or p-values.

## 6. Results (populate only from executed final study)

Tables: configuration; paired outcome table by scenario/policy with sample size; delivery/delay/energy frontier; urgent and non-urgent outcomes; outage recovery/censoring; language/category errors if sub-study performed; sensitivity and resource usage. Charts must originate from saved results. Include tests/invariants and reproducible seeds. A single demo is illustrative only.

## 7. Discussion and limitations

No physical radio model, geographic data, protocol-security guarantee, validated battery lifetime, real infrastructure access or emergency-dispatch authority. Synthetic generator assumptions, finite grid/horizon, queue semantics, fixed modeled cost, simplified mobility, classifier vocabulary and dependent observations limit external validity. Availability and coverage estimates are not physical network maps. Model forecasts are conditional on selected assumptions and never actual delivery guarantees. Discuss human oversight, unknown conditions, reproducibility, accessibility (Arabic/English RTL), and the inability to make actual clinical or rescue recommendations.

## 8. Future research and ethics

Only an independently authorized lab study could compare virtual assumptions to benign controlled measurement, as described in ROADMAP.md. No hardware purchases, radio transmission, operational networks, field tests or real records are authorized by this paper. Real responders use approved procedures and systems. Potential institutional review and actual operational suitability are out of scope.

## 9. Conclusion and artifacts

Restate findings only after actual experiments. Publish reproducible simulator source, automated tests, generator and synthetic data, code revision/version, run configs, metric definitions and limitations. A private research repository is not official certification.

### Arabic synopsis

«وصل» مختبر بحثي مستقل يحاكي تبادل الرسائل بين فرق إنقاذ وأجهزة ومراكز تنسيق افتراضية أثناء انقطاع البنية التحتية للاتصالات. يهدف البحث إلى مقارنة نجاح التسليم والتأخير واستهلاك الطاقة الافتراضي وأداء الرسائل العاجلة ضمن سيناريوهات قابلة للتكرار. جميع الأحداث والمواقع والبلاغات افتراضية؛ لا يرسل التطبيق بلاغات حقيقية ولا يتصل بشبكات الطوارئ ولا يحدد الأولوية الطبية الفعلية. لا توجد نتائج مفترضة أو ادعاءات باعتماد رسمي.
