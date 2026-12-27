# WASL | وصل — Synthetic emergency communication research

## Scope

WASL is a fictional, civilian classroom communications model. It is independent research, not an actual network simulator, radio model, emergency service, medical triage tool, real dispatch system or operational recommendation. No actual device, infrastructure, telemetry, location, channel, frequency or emergency service is accessed. All settings are toy-model abstractions. No claim of NCSC affiliation, endorsement, compliance or real performance is made.

## Bilingual lexical classification

The classifier is deterministic rule-based software, not a language model. It classifies **fictional message wording**, not people, genuine urgency, clinical acuity, source authenticity or safety. Input must be nonempty text up to 2,000 characters and language auto/en/ar. Both English and Arabic phrases are scanned even in a mixed-language message. Unicode normalization, Arabic alef/ya/ta-marbuta variants and diacritic removal, case folding and whole-token phrase matching reduce simple spelling variations; dialect, context, sarcasm and unlisted vocabulary remain limitations.

Rules have five categories: medical, rescue, resource, safety, routine. Priority tags are low, normal, high, critical. These are **lexical cue levels for the classroom exercise only**, not validated triage criteria. Highest configured cue is selected; evidence records actual matched phrase, category, priority, language, normalized keyword, 1-based word index and potential negation context. Long overlapping same-category cues are collapsed. Multiple categories and possible nearby negation are explicitly flagged. Negated or ambiguous danger wording does not silently lower the priority; a fictional human reviewer resolves ambiguity. No cue yields routine/unclear with normal priority and limited confidence, never proof of safety.

Confidence is an explicitly uncalibrated lexical cue-coverage heuristic, not a probability or real severity measure. Each result contains English/Arabic rationale, uncertainty, review flag, scope disclaimer and original category/priority. Human override must include a valid category and/or priority and a nonempty reason; original result and evidence are retained. Overrides affect fictional model interpretation only and are not real dispatch, authorisation or instructions.

API: classify(text,language='auto',override=None), also classify_message. Optional override has priority/category and reason keys. Every result requires review. The module stores no messages, contacts, transcripts or actual data.

## Research experiment

Three toy-model strategies are direct, store_forward and adaptive. Such names describe isolated abstract message-state rules, not deployable protocols or actual communication configuration. The simulator defines abstract device availability, a dimensionless energy budget, processing/storage slots and a dimensionless adjacency parameter. These are not physical network, equipment, distance, coverage, battery or RF measurements.

A master seed generates a unique deterministic set of trial seeds. The same seed list and base configuration are applied to each strategy; only strategy changes. Different strategy branches can nevertheless have different internal paths. The simulation outputs actual fictional outcomes; the aggregation does not generate or invent results.

Metrics:
- delivery_success: delivered share of generated messages, percent; no generated messages means null.
- mean_delivery_minutes and p95_delivery_minutes: observed average and per-run 95th percentile among delivered messages only. No deliveries means null, not zero. A mean across run-level P95 results is not the pooled P95 across all messages.
- energy_used and energy_remaining: abstract dimensionless resource units, not actual power consumption.
- urgent_undelivered: critical/high-tag messages not delivered at horizon (including pending/dropped); lexical/model labels only.
- availability: fictional mean device availability, not physical network coverage or actual emergency reliability.
- mean_outage_recovery_minutes: completed interruption episodes only; outage_recovery_count and outage_recovery_censored accompany it. No observed completions means null. outage_observation_fraction is completed divided by all observed/censored episodes; null if no episodes.
- delivered, total_messages, dropped, pending, duplicate events suppressed, fictional acknowledgement count, online/total devices and queued copies. Message accounting consistency checks total = delivered + dropped + pending; this is only a bookkeeping invariant.

Summary statistics are actual arithmetic means, sample-based two-sided approximate Student-t 95% mean intervals (critical-value table through 30 degrees of freedom, Cornish-Fisher expansion thereafter), linearly interpolated p50/p95 of run-level statistics and observed sample count n. Nulls excluded; n=0 means all null, n=1 has no confidence interval. Intervals can extend beyond natural metric bounds. Paired differences compare identical trial seeds; reference is direct when selected, otherwise first selected. Positive differences do not necessarily indicate better outcomes.

Report comparison of observed model trade-offs and retain seeds, exact configuration, raw CSV and limits. No operational strategy, location or equipment recommendation is derived; a result from a toy model cannot establish effectiveness in any real emergency or real system.

## Stable research Python API

- run_experiment(config=None,runs=20,seed=42,strategies=None): one to 100 replications per selected strategy; returns JSON-ready configuration, exact seeds, strategy summaries, raw trial rows, reference, paired differences, message integrity counts, primary metrics and bilingual limitations.
- interval(values): summary mean, low/high interval, p50/p95 and n; missing observations stay missing.
- export_csv(result): actual raw trial values; missing values blank, numeric values not replaced by zeros.
- report(experiment): bilingual Markdown research report from actual outcomes and recorded configuration.

## Tests

Run python -B -m unittest discover -s tests -p test_classification.py -v and python -B -m unittest discover -s tests -p test_research.py -v. Tests use exclusively fictional texts and actual classroom simulator results. They cover bilingual phrase matching, whitespace/diacritics, ambiguity/negation, unknown text, override history, mixed language, validation, seed reproducibility/pairing, means and paired intervals, missing/censored durations, message accounting, CSV and Arabic/English report. They do not establish real-world triage accuracy or validate an emergency communication system.
