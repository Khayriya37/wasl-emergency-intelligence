# WASL | وصل — future civilian communications hardware research roadmap

**Current scope**: functioning offline civilian emergency communications software simulation, with fictional participants and abstract geography. Hardware is not required. This roadmap is a conceptual future research path only: no purchases, external communications, physical testing, wireless configuration, network modification or integration with actual emergency services has been authorized or undertaken.

## Research rationale

The [ITU Guidelines for national emergency telecommunication plans (2020)](https://www.itu.int/pub/D-HDB-EMER-2020/en) describe coordinated planning to preserve reliable communication across disaster-management phases. An isolated lab could investigate queue persistence, acknowledgment semantics, prioritization and energy-measurement repeatability. It is not a substitute for institutional emergency plans or communications equipment and is not intended for operational deployment.

## Gated development sequence

| Phase | Proposed work after explicit authorization | Evidence / decision gate |
|---|---|---|
| 0. Software-only (current) | Repeatable synthetic events, direct/store-and-forward/adaptive comparison, virtual outage and battery models, bilingual fictional-message priority. | Unit/model tests, seed/config exports, uncertainty and limitations; no hardware. |
| 1. Design and governance | Create an independent risk and privacy assessment and a fictional-data test protocol. Specify abstract device emulator interface and count/capacity limits. | Supervisor and lab owner approval; written allowed data, equipment, location and scope; budget/procurement approval separate. |
| 2. Benchtop emulation | If approved, a few low-cost general-purpose development boards or existing lab computers could emulate a small fictional network through an institution-approved isolated fixture, without radio transmission or public-network access. | Inventory and IT authorization; no public or agency operational connectivity; confirm devices run deterministic synthetic workloads; qualified supervision. |
| 3. Measurements | In that separate approved lab, compare simulated message accounting to measured application-level processing, storage, and energy use using approved measurement equipment. | Record hardware versions, calibration, measurement uncertainty, repeated trials, failures; never compare simulator abstract energy units directly with a battery-life claim without validation. |
| 4. Security review | Define device enrollment, access-control roles, key custody, data lifetimes and recovery; use supported standard libraries reviewed by institution. | Independent review, threat model, test vectors and reproducible acceptance criteria. |
| 5. Separate proposal only | Discuss whether any future non-operational institutional exercise is worthwhile. | Separate authorization and review of regulatory, safety, accessibility and operational requirements. No field test or deployment is part of WASL. |

## Conceptual component architecture

- **Research controller**: isolated synthetic scenario generator, time control, seed/config metadata.
- **Virtual-to-lab adapter interface**: typed fictional messages, status and acknowledgment events; no host command execution or access to network settings.
- **Generic authorized lab compute endpoints**: local application processing, bounded storage and energy measurement roles only. No recommendation of radio protocol settings, antenna, actual network topology, spectrum or operating range.
- **Measurement logger**: anonymized synthetic IDs, timestamps, counts; compare against software model.
- **Human research supervisor**: controls fixture access, approves scope and retains an immediate stop mechanism; no real dispatch or life-critical actions.

Source code should keep the simulator independent of any future device adapter. A hypothetical hardware layer must have distinct packages, configuration, security review and tests. No adapter is implied to exist today.

## Security design commitments for a future lab

Never invent encryption or key exchange. An approved design should use an institution-reviewed, maintained standard cryptographic and transport library (for example a supported TLS implementation through an approved platform, or a maintained library such as OpenSSL where the platform and review permit). Cryptographic design, key custody, identity provisioning, replay protection, authentication, revocation and protected logs require separate review and test vectors. The current virtual ACK is abstract event accounting, not actual cryptographic authentication or proof of receipt. Do not infer network confidentiality from offline operation.

No device purchase, transmission, channel configuration, interference testing, field route, communications-coverage plan, real responder data or government records are included in this roadmap. If later authorized, qualified institution personnel must determine any applicable lab and telecommunications rules, licensing and approvals. All exercises remain fictional and clearly marked, including generated medical/rescue messages.

## Stop conditions

Do not progress if the scope or approvals are missing, a real network/identifier appears, synthetic message text could be mistaken for a live emergency, an adapter exposes host commands, an endpoint becomes externally reachable, or data leave the approved fixture. Pause, contain within the authorized lab and obtain separate review before resuming. Real emergency services must continue to use their established official systems and procedures.
