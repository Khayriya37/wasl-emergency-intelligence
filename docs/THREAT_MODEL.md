# WASL threat model and operational boundary

WASL models civilian emergency-message delivery in a fictional environment. It never sends, receives, or manipulates actual emergency messages, radio traffic, wireless settings, network infrastructure, maps or device coordinates. The local HTTP/browser connection, if used, is only the application interface. Internal device links, movements, outages, storage, ACKs and batteries are software objects and abstract units.

## Assets and trust boundaries

- Seed/configuration, fictional participant/device IDs, position coordinates in an abstract grid, queue/duplicate/ACK state, energy counts and message categories/priority.
- Generated data, experiment metrics, export files and researcher decisions including priority overrides.
- Local application process and browser; operating system, radios, networks, actual communications equipment and agency systems are outside the simulation.
- Only fictional test messages; no patient details, names, addresses, phone numbers, actual callsigns, location data, operational schedules, emergency channels, credentials, or government records.

## Threats and controls

| Threat | Design boundary or expected verification | Residual limitations |
|---|---|---|
| Message mistaken for live dispatch | Clearly label synthetic records, fictional device names, abstract grid, and simulated time; no actual send/dispatch integration. | Exports may be misrepresented outside the app; maintain labels when sharing. |
| Host or network misuse | No hardware control, external endpoints, real location/map service, arbitrary source/destination host, shell/network commands or device adapters in simulation. | Source modifications or compromised local systems can breach design; prototype is not a secure communications product. |
| Malformed synthetic inputs | Validate bounded numeric settings, category, IDs, priority and known scenario/strategy values. Bound queue capacity, message count and horizon. | Incomplete input validation possible; tests do not establish exhaustive coverage. |
| Duplicate or erroneous ACK state | Unique simulated message identity, recipient check and duplicate accounting; confirm delivered-once semantics and separately measure acknowledgments. | No cryptographic message authentication, non-repudiation or adversarial protocol reliability. |
| Resource counter bug | Nonnegative energy/storage, explicit drops/pending and finite simulated time, modeled processing limits; test conservation/accounting. | Virtual values are not calibrated to a specific battery, device, radio or throughput. |
| Misclassification | Bilingual fictional dataset; human override of virtual category/priority; record and evaluate disagreement and urgent false negatives. | Keyword/statistical classifier cannot determine actual clinical or rescue severity, dialect/ambiguity failure possible. |
| Real-world overgeneralization | Compare only simulated scenarios, show sample size/seeds, uncertainty, censored messages and assumptions. | No actual connectivity/coverage guarantee, public-safety certification, actual delivery guarantee or emergency procedure. |
| Confidential data leak | No real records; local-only application with no remote inference/CDNs/telemetry, no live resource access. | Local files/browser, OS and project exports are not automatically encrypted; local attackers can alter data. |
| Research contamination | Separate synthetic test/train if learning is used, paired seed comparisons, preserve raw data and count unsuccessful runs. | Synthetic generator assumptions and version drift can bias outcomes. |
| Inaccurate visualization | Draw movement, links, statuses and deliveries from state/events. Identify aggregate availability and visual coverage as modeled estimates. | Rendering interpolation is not actual tracking, signal measurement, or operational geographic coverage. |

## Acceptance checklist

- Confirm no external network endpoint or data source is necessary; examine local server binding and static assets.
- Exercise duplicate handling, full queue, unavailable battery, reconnection, synthetic ACK progress and bounded processing; verify counts reconcile under defined model semantics.
- Test priority override with legitimate fictional IDs and rejection of invalid input. The user decides simulated classifications, not real emergency severity.
- Fixed seed repeatability for exogenous scenario, message generation, movement and policy outputs except machine-dependent timing. Compare identical constraints.
- Confirm maps/coverage, alerts and estimates are synthetic and no actual addresses or responder positions are captured.
- Confirm synthetic exports contain only research data and never claim actual emergency communication readiness.

An independent institutional security, privacy and safety review would be necessary before even a restricted hardware experiment. This repository is not authorized or approved by Bahrain's NCSC, emergency services, or telecommunications authorities.
