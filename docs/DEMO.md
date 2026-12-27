# WASL | وصل — five-minute research demonstration

**Audience:** civilian emergency communication researchers and government technology departments; no official affiliation or endorsement. Every participant, message, movement and outage is fictional.

Preflight: open the local application using the README, choose a short scenario and a recorded seed (42 is suggested), ensure no real address or network is used. Use actual outputs only. The animated grid represents model state, not a map or radio coverage measurement.

| Time | Interaction | Narration |
|---|---|---|
| 00:00–00:45 | Open command-centre visualization | Identify fictional devices/roles, battery bars, queue/capacity and modeled links. Explain abstract energy and coordinates. |
| 00:45–01:40 | Start outage scenario with store_forward or adaptive | Watch the modeled links/outage state, queue growth and message movement. Pause and inspect one generated event. No actual messages are sent. |
| 01:40–02:30 | Inspect message details and classification | Show a generated medical/rescue/resource/safety/routine message, lexical evidence and priority. Switch Arabic/English if available; demonstrate a human override of a fictional message. No triage decision. |
| 02:30–03:10 | Advance reconnection | Point to actual delivery, ACK, duplicate suppression and pending records; some messages may remain undelivered or drop. A simulated ACK does not authenticate an actual message. |
| 03:10–04:20 | Run short matched-seed experiment | Compare direct, store_forward and adaptive in the same scenario/configuration. Read delivery success, delay where observed, urgent undelivered and abstract energy from actual computed values, with sample counts and intervals. |
| 04:20–05:00 | Report/export and limitations | Export results as supported. Describe unresolved messages, uncertainty and limitations; show future conceptual roadmap only. No promise of actual emergency delivery or battery life. |

### Opening

"WASL is an offline civilian emergency communication research simulation. We examine how fictional devices exchange modelled messages when links and resources become unavailable, and compare delivery, delay, priority and energy accounting across different strategies."

### افتتاحية بالعربية

«وصل مختبر بحثي مستقل يحاكي تبادل الرسائل بين أجهزة وفرق طوارئ افتراضية أثناء الانقطاع، ويقارن كفاءة تسليم الرسائل والتأخير والطاقة الافتراضية. جميع الأسماء والمواقع والبلاغات المعروضة خيالية، ولا يتصل النظام بأي شبكة طوارئ أو أجهزة حقيقية.»

### Sample demonstration classification input (fictional, not an actual emergency)

- English: "Training scenario: fictional clinic requests additional water supplies."
- Arabic: «سيناريو تدريبي افتراضي: يطلب المركز التجريبي إمدادات مياه إضافية.»

The exact classifier category/priority and evidence should be shown from the app, not assumed; ambiguous responses illustrate the need for review. Do not send these messages outside the simulator.

### Questions

- "What would happen in a real emergency?" WASL cannot answer; actual systems and official procedures differ and are not tested.
- "Can this run on portable equipment?" It runs as a local CPU-first simulation. Hardware roadmap is conceptual and would require separate approval and testing.
- "Does adaptive win?" Read the actual results under the exact seeds/scenario. No general conclusion from a small demonstration.
- "Is a delivered message secure?" A modeled delivery/ACK is an accounting event, not cryptographic transport, authentication or non-repudiation.
- "What is Bahrain relevance?" Public resilience and RDI goals motivate the research question; no official programme or deployment claim.
