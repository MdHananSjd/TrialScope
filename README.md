# TrialScope
> **Production-Grade, Reasoning-First RAG Core for Autonomous Clinical Trial Regulatory Auditing**

TrialScope is a high-performance, domain-specific Retrieval-Augmented Generation (RAG) platform engineered to automate compliance pre-screening for clinical trial protocols against dynamic statutory frameworks. 

Traditional naive RAG architectures rely on mathematical token similarity (vector embeddings) and rigid text splitting—which inherently destroy the dense hierarchy, nested provisions, and cross-references found in government gazettes. TrialScope solves this by bypassing vector databases entirely, implementing a **vectorless, deterministic hierarchical tree-indexing paradigm** that maps unstructured legal corpora into machine-readable JSON nodes for exact algorithmic navigation.

---

## 🛠️ The Technical Stack & Architecture

### Backend Core & API Engineering
* **Asynchronous Execution Framework:** Built entirely on **FastAPI (Python)** leveraging asynchronous handlers (`async/await`) to process heavy multi-page protocol payloads with minimal blocking latency.
* **Type Safety & Data Contracts:** Strict data validation at the boundaries enforced via **Pydantic v2 Core** schemas, ensuring zero-malformed inputs ever reach downstream processing pipelines.
* **Traffic Control & Mitigation:** Native IP-based endpoint protection and sliding-window rate limiting orchestrated through **Slowapi**.

### Ingestion & Data Structuring Pipeline
* **High-Fidelity Layout Parsing:** Utilizes **LlamaParse / PaddleOCR** to isolate multi-column layouts, tabular data, and complex headers from scan-heavy Government Gazettes into structured Markdown.
* **Deterministic Tree Construction:** An LLM-in-the-loop compilation script matches flat markdown strings into hierarchical, nested JSON indices corresponding structurally to **Chapters -> Rules -> Sub-rules -> Appendices**.

### Vectorless Reasoning Engine
* **Algorithmic Node-Navigation:** Replaces approximate k-NN (k-nearest neighbors) semantic vector searches with an LLM-guided tree-crawler. The engine algorithmically traverses the JSON structural branches like a human legal expert, ensuring absolute context retention across inter-dependent regulatory articles.

### Security, Guardrails & Compliance Telemetry
* **DPDP-Compliant Preprocessing:** Implements a localized, asynchronous privacy safety net before outbound LLM API routing. Incoming payloads pass through a custom **SpaCy Named Entity Recognition (NER)** + Regex regex-matching pipeline that permanently scrubs Indian Patient Identifiers (including Aadhaar formats, local phone syntaxes, and UHID numbers).
* **Credential Isolation:** Strict backend proxy configuration—zero third-party API keys or raw weights are exposed to the user client interface.

### Programmatic Evaluation
* **Automated Benchmarking Suite:** Features an offline evaluation harness driven by **Ragas** to programmatically benchmark code modifications against a hand-curated gold-standard regulatory verification dataset, calculating precise metrics for **Faithfulness, Context Recall, and Answer Relevance**.
