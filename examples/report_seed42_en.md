# WASL | وصل — Classroom communications research report

> Independent fictional civilian exercise. Not an operational communications, radio, emergency prioritisation or dispatch recommendation.

## Experiment configuration

Master seed: 42
Replications per strategy: 20
Derived seeds: [2746317213, 478163327, 107420369, 3184935163, 1181241943, 1051802512, 958682846, 599310825, 3163119785, 440213415, 2906402157, 3181143731, 3831882064, 2342331444, 373399426, 2536146025, 1812140441, 136505587, 127978094, 402418010]
Recorded toy-model settings: {"battery": 100.0, "devices": 18, "interval_minutes": 5, "message_rate": 4, "name": "WASL classroom exercise", "processing": 3, "range": 3.5, "scenario": "combined", "seed": 42, "steps": 36, "storage": 12, "strategy": "adaptive", "uncertainty": 1.0}

Synthetic topology, generated messages and model energy are abstractions, not real network measurements or settings.

## Observed strategy outcomes

Actual simulation results. Mean and approximate two-sided 95% Student-t intervals; unavailable duration values are not zero.

| Strategy | Measure | Unit | Mean | 95% interval | P50 | P95 | n |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Direct (toy model) | Delivered-message share | % | 38.8204 | 35.6406 – 42.0002 | 39.3772 | 50.0269 | 20 |
| Direct (toy model) | Mean observed delivery delay | min | 19.2188 | 17.4399 – 20.9976 | 19.0385 | 24.9014 | 20 |
| Direct (toy model) | Within-run delivery delay P95 (delivered only) | min | 85.5 | 74.4223 – 96.5777 | 85 | 120.25 | 20 |
| Direct (toy model) | Synthetic energy used | model units | 169.53 | 168.3049 – 170.7551 | 169.42 | 173.94 | 20 |
| Direct (toy model) | Synthetic energy remaining | model units | 1,490.1584 | 1,481.9271 – 1,498.3898 | 1,487.151 | 1,520.2171 | 20 |
| Direct (toy model) | Critical/high-priority messages undelivered | count | 55.4 | 52.0135 – 58.7865 | 55.5 | 64.4 | 20 |
| Direct (toy model) | Mean fictional device availability | % | 95.0617 | 95.0617 – 95.0617 | 95.0617 | 95.0617 | 20 |
| Direct (toy model) | Mean completed outage duration | min | 20 | 20 – 20 | 20 | 20 | 20 |
| Direct (toy model) | Completed outage observations | count | 8 | 8 – 8 | 8 | 8 | 20 |
| Direct (toy model) | Censored outage episodes | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Direct (toy model) | Share of outages observed complete | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Direct (toy model) | Delivered messages | count | 70.05 | 63.9244 – 76.1756 | 69.5 | 92.1 | 20 |
| Direct (toy model) | Total generated messages | count | 180.15 | 177.7575 – 182.5425 | 180 | 189.05 | 20 |
| Direct (toy model) | Dropped messages | count | 0.85 | 0.2566 – 1.4434 | 0 | 4 | 20 |
| Direct (toy model) | Pending messages | count | 109.25 | 104.0988 – 114.4012 | 110 | 128.1 | 20 |
| Direct (toy model) | Duplicate events suppressed | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Direct (toy model) | Fictional receipt events | count | 70.05 | 63.9244 – 76.1756 | 69.5 | 92.1 | 20 |
| Direct (toy model) | Available devices at horizon | count | 18 | 18 – 18 | 18 | 18 | 20 |
| Direct (toy model) | Total fictional devices | count | 18 | 18 – 18 | 18 | 18 | 20 |
| Direct (toy model) | Message copies queued at horizon | count | 109.25 | 104.0988 – 114.4012 | 110 | 128.1 | 20 |
| Store/forward (toy model) | Delivered-message share | % | 54.2483 | 48.8325 – 59.6641 | 53.2983 | 73.9417 | 20 |
| Store/forward (toy model) | Mean observed delivery delay | min | 41.787 | 37.2195 – 46.3545 | 41.3775 | 60.7411 | 20 |
| Store/forward (toy model) | Within-run delivery delay P95 (delivered only) | min | 100.5 | 88.9385 – 112.0615 | 100 | 135 | 20 |
| Store/forward (toy model) | Synthetic energy used | model units | 257.3275 | 254.7162 – 259.9388 | 257.22 | 264.9125 | 20 |
| Store/forward (toy model) | Synthetic energy remaining | model units | 1,402.361 | 1,393.8051 – 1,410.9168 | 1,399.679 | 1,432.5671 | 20 |
| Store/forward (toy model) | Critical/high-priority messages undelivered | count | 41.95 | 37.0427 – 46.8573 | 42.5 | 57.35 | 20 |
| Store/forward (toy model) | Mean fictional device availability | % | 95.0617 | 95.0617 – 95.0617 | 95.0617 | 95.0617 | 20 |
| Store/forward (toy model) | Mean completed outage duration | min | 20 | 20 – 20 | 20 | 20 | 20 |
| Store/forward (toy model) | Completed outage observations | count | 8 | 8 – 8 | 8 | 8 | 20 |
| Store/forward (toy model) | Censored outage episodes | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Store/forward (toy model) | Share of outages observed complete | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Store/forward (toy model) | Delivered messages | count | 97.85 | 87.7845 – 107.9155 | 98 | 132.55 | 20 |
| Store/forward (toy model) | Total generated messages | count | 180.15 | 177.7575 – 182.5425 | 180 | 189.05 | 20 |
| Store/forward (toy model) | Dropped messages | count | 0.75 | 0.145 – 1.355 | 0 | 4 | 20 |
| Store/forward (toy model) | Pending messages | count | 81.55 | 72.287 – 90.813 | 85 | 103.5 | 20 |
| Store/forward (toy model) | Duplicate events suppressed | count | 1,419.35 | 1,153.6647 – 1,685.0353 | 1,350 | 2,115.35 | 20 |
| Store/forward (toy model) | Fictional receipt events | count | 97.85 | 87.7845 – 107.9155 | 98 | 132.55 | 20 |
| Store/forward (toy model) | Available devices at horizon | count | 18 | 18 – 18 | 18 | 18 | 20 |
| Store/forward (toy model) | Total fictional devices | count | 18 | 18 – 18 | 18 | 18 | 20 |
| Store/forward (toy model) | Message copies queued at horizon | count | 81.55 | 72.287 – 90.813 | 85 | 103.5 | 20 |
| Adaptive (toy model) | Delivered-message share | % | 54.5051 | 48.7711 – 60.2391 | 53.231 | 74.566 | 20 |
| Adaptive (toy model) | Mean observed delivery delay | min | 31.6694 | 28.5924 – 34.7463 | 32.5523 | 40.5195 | 20 |
| Adaptive (toy model) | Within-run delivery delay P95 (delivered only) | min | 99 | 87.6473 – 110.3527 | 100 | 130.5 | 20 |
| Adaptive (toy model) | Synthetic energy used | model units | 255.5425 | 252.8327 – 258.2523 | 256.445 | 262.5175 | 20 |
| Adaptive (toy model) | Synthetic energy remaining | model units | 1,404.146 | 1,395.7744 – 1,412.5175 | 1,401.429 | 1,435.3021 | 20 |
| Adaptive (toy model) | Critical/high-priority messages undelivered | count | 27.15 | 22.914 – 31.386 | 29 | 36.65 | 20 |
| Adaptive (toy model) | Mean fictional device availability | % | 95.0617 | 95.0617 – 95.0617 | 95.0617 | 95.0617 | 20 |
| Adaptive (toy model) | Mean completed outage duration | min | 20 | 20 – 20 | 20 | 20 | 20 |
| Adaptive (toy model) | Completed outage observations | count | 8 | 8 – 8 | 8 | 8 | 20 |
| Adaptive (toy model) | Censored outage episodes | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Adaptive (toy model) | Share of outages observed complete | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Adaptive (toy model) | Delivered messages | count | 98.3 | 87.632 – 108.968 | 96 | 130.85 | 20 |
| Adaptive (toy model) | Total generated messages | count | 180.15 | 177.7575 – 182.5425 | 180 | 189.05 | 20 |
| Adaptive (toy model) | Dropped messages | count | 0.4 | 0.12 – 0.68 | 0 | 1.05 | 20 |
| Adaptive (toy model) | Pending messages | count | 81.45 | 71.3579 – 91.5421 | 85.5 | 110.7 | 20 |
| Adaptive (toy model) | Duplicate events suppressed | count | 1,382.05 | 1,129.8201 – 1,634.2799 | 1,353 | 2,180.3 | 20 |
| Adaptive (toy model) | Fictional receipt events | count | 98.3 | 87.632 – 108.968 | 96 | 130.85 | 20 |
| Adaptive (toy model) | Available devices at horizon | count | 18 | 18 – 18 | 18 | 18 | 20 |
| Adaptive (toy model) | Total fictional devices | count | 18 | 18 – 18 | 18 | 18 | 20 |
| Adaptive (toy model) | Message copies queued at horizon | count | 81.45 | 71.3579 – 91.5421 | 85.5 | 110.7 | 20 |

## Paired-seed comparison

Reference: Direct (toy model)

Difference = selected strategy minus reference within equal trial seed. Positive is not necessarily better; examine trade-offs and missing observations.

| Strategy | Measure | Mean difference | 95% interval | n |
| --- | --- | --- | --- | --- |
| Store/forward (toy model) | Delivered-message share | 15.4279 | 11.8393 – 19.0165 | 20 |
| Store/forward (toy model) | Mean observed delivery delay | 22.5682 | 18.3339 – 26.8025 | 20 |
| Store/forward (toy model) | Within-run delivery delay P95 (delivered only) | 15 | 0.5351 – 29.4649 | 20 |
| Store/forward (toy model) | Synthetic energy used | 87.7975 | 84.898 – 90.697 | 20 |
| Store/forward (toy model) | Critical/high-priority messages undelivered | -13.45 | -17.6784 – -9.2216 | 20 |
| Store/forward (toy model) | Mean fictional device availability | 0 | 0 – 0 | 20 |
| Store/forward (toy model) | Mean completed outage duration | 0 | 0 – 0 | 20 |
| Store/forward (toy model) | Completed outage observations | 0 | 0 – 0 | 20 |
| Store/forward (toy model) | Censored outage episodes | 0 | 0 – 0 | 20 |
| Store/forward (toy model) | Share of outages observed complete | 0 | 0 – 0 | 20 |
| Adaptive (toy model) | Delivered-message share | 15.6847 | 12.1234 – 19.246 | 20 |
| Adaptive (toy model) | Mean observed delivery delay | 12.4506 | 9.4924 – 15.4088 | 20 |
| Adaptive (toy model) | Within-run delivery delay P95 (delivered only) | 13.5 | 0.0232 – 26.9768 | 20 |
| Adaptive (toy model) | Synthetic energy used | 86.0125 | 82.9656 – 89.0594 | 20 |
| Adaptive (toy model) | Critical/high-priority messages undelivered | -28.25 | -32.1 – -24.4 | 20 |
| Adaptive (toy model) | Mean fictional device availability | 0 | 0 – 0 | 20 |
| Adaptive (toy model) | Mean completed outage duration | 0 | 0 – 0 | 20 |
| Adaptive (toy model) | Completed outage observations | 0 | 0 – 0 | 20 |
| Adaptive (toy model) | Censored outage episodes | 0 | 0 – 0 | 20 |
| Adaptive (toy model) | Share of outages observed complete | 0 | 0 – 0 | 20 |

## Message accounting checks

Generated messages equal delivered + dropped + pending, as a model bookkeeping check only.

| Strategy | Passed | Failed | Unknown |
| --- | --- | --- | --- |
| Direct (toy model) | 20 | 0 | 0 |
| Store/forward (toy model) | 20 | 0 | 0 |
| Adaptive (toy model) | 20 | 0 | 0 |

## Interpretation and reproducibility

Consider the observed trade-offs among delivered share, conditional delay, model energy, undelivered urgent count and device availability. Do not infer safer real communications or operational superiority from a toy model. Retain seeds, configuration and raw rows for repeatable research.

## Research limitations

- Fictional civilian classroom simulation only. No actual device, network, radio, location, telemetry, emergency service or dispatch is contacted or measured.
- Range is an abstract model adjacency parameter, not distance, real-world coverage or signal performance. Energy units are dimensionless, not battery chemistry, joules or measured power.
- All strategies use the same derived seeds for exogenous synthetic conditions. Internal policy paths can differ; paired seeds are not proof of identical draws.
- Two-sided 95% Student-t intervals describe the simulated mean across replications under current assumptions, not real-world uncertainty. They can extend beyond natural metric bounds.
- Delivery delay measures delivered messages only; a run with no deliveries has null delay. A mean of per-run P95 values is not the pooled 95th percentile of all deliveries.
- Urgent undelivered is the count of critical/high-priority messages not delivered by the simulated horizon, including pending and dropped messages. No claim about actual emergency priority or protection is implied.
- Outage recovery duration covers completed fictional episodes only. Censored episodes are counted separately; no completed outage gives null, not zero. Availability is the engine's fictional mean device availability, not real network reliability.
- Strategy results illustrate toy-model trade-offs, not operational communication or emergency-policy recommendations. Human review and separate independent validation are required.
