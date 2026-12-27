# WASL model and measurement contract

## Scope

WASL is an offline educational software model. No real emergency service, radio, network, device, geography, location, operational planning, dispatch or physical action is connected. It does not model radio propagation, communications protocols, real battery drain, deployment or actual coverage. Coordinates are abstract points in a bounded 0–10 classroom square; range, time intervals and energy are teaching parameters, not measured data. It must not direct emergency response.

Only fictional messages should be entered. User-added text remains in the local snapshot and intervention journal, so do not enter actual personal, emergency or operational information. Pre-generated messages contain fictional category labels. Local bilingual keyword classification is heuristic, reviewable and not AI inference. Human changes affect only the exercise.

## Interface

- default_config() gives baseline; validate(config) checks allow-list and bounds.
- Simulator(config=None,state=None,record_history=True), Simulator.from_state(state), snapshot(), step(), run(steps=None), pause(), replay(tick).
- enqueue_message(source_id,destination_id,text,language="auto",category=None,priority=None) and alias add_message generate a fictional local message. Missing category or priority uses the local keyword classifier if present, otherwise neutral defaults. Explicit reviewed category/priority may be provided.
- override_priority(message_id,priority,reason) changes pending messages only; original and new priority and human reason remain in the journal.
- set_device_available(device_id,available) and set_location(device_id,x,y) change simulated values only. Manual availability cannot remove scheduled interruptions or restore depleted energy.
- initial_state(config), step(state), simulate(config), simulate_metrics(config), compare(config,strategies=None). The one-run compare returns measured metrics under a common seed. Research repetitions are in research.py.

| Config | Default | Bound |
|---|---:|---|
| seed | 42 | unsigned 32-bit |
| steps | 36 | 1–120 |
| interval_minutes | 5 | 1–30 |
| devices | 18 | 8–40 |
| message_rate | 4 | 1–12 |
| battery | 100 | 10–300 abstract energy units |
| processing | 3 | 1–12 message slots per tick |
| storage | 12 | 1–80 pending-message slots |
| range | 3.5 | 0.5–8 abstract grid units |
| uncertainty | 1 | 0–2 |
| strategy | adaptive | direct, store_forward, adaptive |
| scenario | combined | normal, mobility, outage, battery_constraint, congestion, combined |

## Model

Virtual participants use five rotating role labels: responder, medical team, vehicle, shelter, coordination centre. Each has a virtual portable device represented by the same record structure. Participants occupy seeded abstract points. Generic interruption episodes are created only in outage/combined scenarios. Mobility changes fictional positions within the coordinate bounds; no actual geographic relationships exist.

Stable named random streams are seeded with seed plus semantic keys. Each tick advances common exogenous movement, interruption schedules and generated source/destination/category inputs for matched strategies. Congestion/combined increases synthetic demand; battery_constraint/combined increases arbitrary bookkeeping drain; mobility/combined increases abstract position perturbation; outage/combined introduces temporary offline flags. These are fictional teaching parameters, not measured inputs.

Tick sequence:
1. Advance simulated time, update positions and energy bookkeeping.
2. Apply scheduled interruption flags. Availability requires positive budget, no active scheduled interruption, and no manual offline override.
3. Create abstract contact pairs using the fictional distance threshold among available participants. Not actual radio links.
4. Generate fictional messages at tick start. Source storage overflow is counted as dropped.
5. Apply bounded processing slots and energy budgets. Accept at fictional receiver, keep in queue, or change the single logical custody holder. No duplicate physical copies or actual data transfer.
6. Record delivery and immediate virtual receipt acknowledgment. Acknowledgment is bookkeeping, not a return packet or implemented network ACK.
7. Record metrics and compact history. Replay regenerates history and applies local human interventions at their original ticks.

### Strategies

- direct: FIFO pending messages may be received only through a source-to-receiver abstract contact. No intermediary custody.
- store_forward: FIFO with fictional single-custody transfer among eligible abstract peers, bounded storage, processing, energy and seen-message checks.
- adaptive: same toy transfer rules but sorts by critical/high/normal/low priority and creation tick, and excludes low-budget peers from intermediate custody.

No physical resource configuration, tactical route optimization, radio settings or real device actions are proposed. Repeated attempts to select an earlier holder are prevented by a per-device seen list and counted as duplicate custody suppressions (repeated suppression observations, not duplicate real packets). One logical custody record means no logical message duplication. The model allows pending undelivered messages instead of inventing successful delivery. It models no real packet loss, expiry, acknowledgments in transit, signal attenuation, authentication, encryption, error correction, priority legislation, contact forecasting or operational policy.

## Metrics

- total_messages = delivered + pending + dropped. queued_copies = pending. acknowledged = delivered: receipt bookkeeping, not an independent transfer outcome.
- delivery_success = 100 × delivered / total_messages; zero before any messages exist, percent.
- mean_delivery_minutes and p95_delivery_minutes: arithmetic mean and nearest rank 95th percentile of observed accepted-message delays. Delay = receipt tick end minus creation time. Undefined if none delivered (null); pending and dropped excluded. Report together with delivery success to avoid conditioning bias.
- urgent_undelivered: number of critical or high items pending or dropped, using any reviewed priority changes.
- energy_used and energy_remaining: sums of dimensionless participant budgets spent and remaining. Their sum equals the initial budget to rounding tolerance. Not physical energy.
- availability: mean fraction of virtual device-tick observations online across the run, ×100. Initial empty observation convention is 100%. online_devices and total_devices are current counts.
- mean_outage_recovery_minutes: mean elapsed classroom minutes from scheduled interruption start to observed return to online. Undefined if none completed (null). outage_recovery_count and outage_recovery_censored distinguish completed and unobserved scheduled episodes. Manual availability is not a scheduled outage episode but may delay its completion.
- duplicates_suppressed: repeated attempts to transfer custody to a previously seen fictional participant, no real packets.

Comparison measures scenario-dependent toy outcomes without asserting any strategy is best. Matched seed aligns exogenous events, not endogenous outcomes. User-entered messages and overrides are not part of standard seed comparisons. Model outcomes cannot substitute for operational evaluation.

## Tests

Run from the project folder:

    python -B -m unittest discover -s tests -p test_simulator.py -v

Nine tests check config bounds, repeatability, fast-metric equivalence, message and energy accounting, matched exogenous inputs, manual controls and delay measurement, replay/JSON resumption, outage duration observations, scenarios and resource sensitivity. Standard library plus optional local classifier; no external services or devices needed.
