# Architecture and local API

WASL's model is an isolated Python discrete-event simulation. Virtual devices hold abstract positions, bounded message queues, a modeled processing budget and dimensionless energy. Strategy policy makes fictional direct or store-and-forward transitions; acknowledged receipt is model bookkeeping only. The visual map consumes only snapshot coordinates and actual simulated events. No real geography, operational network, network adapters, wireless APIs, sockets to devices or messages to external recipients.

~~~mermaid
flowchart LR
 U[EN / AR operations map] -->|Loopback JSON| API[Local HTTP service]
 API --> S[Seeded discrete simulation]
 S --> Q[Virtual queues and custody]
 Q --> A[Receipt and duplicate bookkeeping]
 S --> E[Dimensionless energy and availability]
 API --> L[Local bilingual lexical classifier]
 L --> H[Fictional human override]
 H --> S
 API --> R[Actual paired-seed research]
 R --> S
 R --> X[CSV and bilingual report]
~~~

GET /api/health, /api/bootstrap, /api/state; POST /api/new (config), /api/step, /api/pause, /api/replay (tick), /api/classify (explicit synthetic flag, text), /api/message (fictional source/destination IDs/text/synthetic confirmation), /api/override (message ID/priority/reason), /api/device (virtual ID/available Boolean), /api/location (virtual ID/abstract x,y), /api/experiment (config and runs). POST requires local request header, application/json and bounded body. No URL fetch, actual network/device address input, real radio or dispatch path. Host/Origin restricted to loopback. State in process memory; export for study reproducibility. No authentication or production-security claim.
