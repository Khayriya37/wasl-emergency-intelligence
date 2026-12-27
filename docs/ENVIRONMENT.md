# CPU-first offline environment

Verified module availability and imports on the connected development machine, 27 December 2026. Checks were read-only and limited to runtime capabilities. No account credentials or user records inspected.

| Capability | Observed |
|---|---|
| CPU / RAM | Earlier verified on this same machine: Intel Core i7-9750H @ 2.60 GHz, 12 logical threads, 15.9 GiB RAM. Current CIM queries in previous task were restricted, not a new hardware measurement. |
| Python | 3.12.1, currently verified |
| NumPy / scikit-learn | 1.26.3 / 1.4.0, successfully imported |
| SciPy | Module discoverable |
| FastAPI / Uvicorn / SimPy / NetworkX | Not discoverable in selected interpreter |
| cryptography | Not discoverable in selected interpreter; not required for a fictional event simulator |
| Node / npm | v24.14.1 / 11.12.1, currently verified |

The preferred stack in the brief is Python, SimPy, NetworkX, FastAPI, React/TypeScript; the final README identifies the actual implementation. Standard-library local HTTP and a finite event/step engine can meet offline research goals without those absent packages. Do not silently assume installed dependencies, make network downloads or claim missing libraries are implemented. No actual device, radio hardware, GPU or paid cloud service required. The current simulator does not provide real cryptographic transport, just abstract communication events.

For future repeatability, capture project version, Python dependencies, seed set, scenario and configuration with each run. Distinguish simulated minutes and energy units from wall-clock runtime and actual battery measurements. Any deployment into a disconnected institutional environment requires the organization's authorized transfer and dependency review; this repository has not been deployed there.
