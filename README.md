# WASL | وصل — Civilian Emergency Communication Intelligence

Independent software research laboratory exploring message continuity, queue management, fictional mobility and energy during infrastructure outages. **All devices, locations, communication events and messages are synthetic.** Not a real mesh network, actual disaster dispatch system, radio simulator or operational emergency tool.

## Functional modules
- Interactive abstract grid: fictional responder, medical team, vehicle, shelter and coordination-centre devices; moving participants, simulated coverage, status, battery, queue, energy, actual message custody movements and simulated acknowledgements.
- Configurable number of devices, synthetic message rate, battery, processing, storage, abstract range and uncertainty. Six generic scenarios, simulated interruptions/reconnection, manual virtual position and availability changes.
- Discrete-event model of direct, store-and-forward, and adaptive priority coordination. Bounded queues, duplicate suppression, delivery bookkeeping, energy accounting, completed and censored outage recovery, step/play/pause/replay and export.
- English/Arabic lexical classifier with transparent cues, heuristic confidence and uncertainty flags, never clinical triage or dispatch. Researcher can queue explicitly fictional exercise text and manually override priority with a recorded reason.
- Matched-seed research runs, actual delivery success and delay, energy use, urgent undelivered, availability, recovery after simulated outage, raw CSV and bilingual report. No fabricated results or real communication.
- Distinct light graphite/white/amber operations map, English/Arabic RTL, message desk and comparative research.

## Run offline
Python 3.12 verified; no paid APIs, GPU, network equipment, external services or packages required. Run LaunchWasl.cmd (Windows) or python -B server.py. Open http://127.0.0.1:8788/ and keep console running. In Operations map select New exercise, configure fictional devices and scenario; Step or Run. Click a virtual device to view queue, battery and modeled coverage. In Message desk classify an explicitly fictional message, queue it and optionally override a pending priority with reason. No actual device or radio is contacted. Research compares all three abstract policies under paired seeds; uncertainty is conditional on the model.

## Test and research
python -B -m unittest discover -s tests -v

node --check web/app.js

18 automated tests passed (9 engine, 4 classification, 3 research, 2 HTTP integration). Isolated browser verified actual state-driven map, step, device interruption/reconnection, local English classification, fictional user-message queue, priority override, real comparisons and Arabic RTL report. Export contents computed and included in examples; native file download was not independently tested.

Actual seed 42 experiment: 20 replications per strategy, 60 total combined scenario trials, 36 steps and 18 virtual devices. Mean message delivery success direct 38.82%, store-and-forward 54.248%, adaptive 54.505%; mean modeled energy units 169.53, 257.327, 255.542 respectively. Results are conditional on synthetic assumptions, not empirical communication performance. Delay is observed only for delivered messages; no real ETA is claimed. Pending messages show the observed delivered-message reference mean, not a forecast.

## Architecture
Browser (HTML/CSS/JS + SVG) → loopback-only JSON API → discrete virtual simulation with model-only queue transfer and acknowledgement accounting → matched-seed research and bilingual CSV/report. Classification uses independent local phrase cues; no generative AI. Start with the provided generated scenarios; there is no real device data ingestion, emergency contact, messaging connector, actual network or radio stack.

See [architecture](docs/ARCHITECTURE.md), [algorithms](docs/ALGORITHMS.md), [methodology](docs/RESEARCH.md), [paper outline](docs/PAPER_OUTLINE.md), [threat model](docs/THREAT_MODEL.md), [conceptual future hardware roadmap](docs/ROADMAP.md), [demo](docs/DEMO.md) and [environment](docs/ENVIRONMENT.md).

## Limits
Synthetic coverage radius is an abstract adjacency parameter, not radio range or distance. Energy units are dimensionless, not actual battery measurements. Receipt bookkeeping is not encrypted or authenticated transport. No actual dispatch, field deployment, hardware purchase or real wireless modification. Future experimental hardware work would require independent authorization, approved isolated bench setup and established library security review; model implementation is not a field-ready communication protocol. No NCSC or institutional endorsement.
