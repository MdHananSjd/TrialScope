# SecureScope 📜🛡️

**A deterministic, evidence-only RAG compliance engine that audits privacy policies and technical architectures against GDPR, CCPA, and DPDP.**

SecureScope ingests statutory data-protection frameworks and a target application's privacy policy, then produces a structured, citation-backed compliance audit. Every finding — `COMPLIANT`, `NON-COMPLIANT`, or `OMISSION_RISK` — is grounded in a retrieved statutory passage. Nothing is asserted without a source chunk to back it up.

---

## Why SecureScope

Manually mapping a privacy policy against GDPR, CCPA, and DPDP clauses is slow, inconsistent, and error-prone. SecureScope treats the audit as a retrieval problem rather than a generation problem:

- **Zero-hallucination policy** — the LLM is only allowed to reason over chunks retrieved from the vector store; it cannot cite a provision it wasn't given.
- **Deterministic output** — `temperature=0.0` and structured prompt templates mean the same policy input produces the same audit output.
- **Evidence-only findings** — every verdict links back to the exact statutory clause that justifies it, so a compliance officer can verify the reasoning, not just trust it.

---

## Key Features

- 📥 **Policy ingestion** — upload a privacy policy PDF and have it chunked, embedded, and staged for audit.
- ⚖️ **Multi-framework auditing** — cross-references the same policy against GDPR, CCPA, and DPDP simultaneously.
- 🔍 **Structured verdicts** — each audit item returns a tag (`COMPLIANT` / `NON-COMPLIANT` / `OMISSION_RISK`), the relevant policy excerpt, and the matched statutory provision.
- 🧾 **Traceable retrieval** — every answer is backed by the specific vector-store chunk(s) used to generate it.
- 🧱 **Modular pipeline** — ingestion, retrieval, and query-answering are cleanly separated across dedicated modules and routes.

---

## Architecture

```mermaid
flowchart TD
    A[User Uploads Privacy Policy PDF] -->|upload_pdfs.py| B[FastAPI Ingestion Router]
    B --> C[load_vector_store.py: Chunking + ETL]
    C -->|gemini-embedding-001, task_type=retrieval_document| D[(Pinecone Serverless<br/>768-dim Vector Store)]

    E[Compliance Standards<br/>GDPR / CCPA / DPDP] -->|Pre-ingested| D

    F[Audit Query Request] -->|ask_question.py| G[RetrievalQA Chain<br/>LangChain Classic]
    D -->|Top-K Relevant Chunks| G
    G -->|llm.py prompt templates| H[Groq Inference<br/>llama3-70b-8192, temp=0.0]
    H --> I[Structured Verdict:<br/>COMPLIANT / NON-COMPLIANT / OMISSION_RISK]
    I --> J[Response to Client]

    K[logger.py] -.->|Tracks events| B
    K -.->|Tracks events| F
```

**Flow summary:**
1. Statutory frameworks (GDPR, CCPA, DPDP) are pre-ingested once into Pinecone as the ground-truth corpus.
2. A user-uploaded privacy policy is chunked and embedded the same way, so both the "law" and the "policy under audit" live in a comparable vector space.
3. An audit query triggers a `RetrievalQA` chain that pulls the most relevant statutory chunks *and* policy chunks.
4. The LLM (Groq-hosted Llama 3 70B, temperature 0.0) is constrained to reason only over the retrieved evidence and must emit a structured, tagged verdict per clause.
5. Every request and response is logged for auditability via `logger.py`.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Execution / Prompt Engine | LangChain Classic (`RetrievalQA`) with custom structured auditing templates |
| Orchestration & Backend API | FastAPI (async request handling, local storage staging, logging) |
| Vector Infrastructure | Pinecone Serverless — 768-dimensional vectors |
| Embedding Model | `gemini-embedding-001` (`task_type="retrieval_document"`) |
| LLM Inference | Groq Infrastructure — `llama3-70b-8192` @ `temperature=0.0` |
| Server Runtime | Uvicorn |

---

## Repository Structure

```text
privacyshield-rag/
├── data/
│   └── storage/
│       ├── compliance_standards/   # Ingested statutory law frameworks (GDPR, CCPA, DPDP)
│       └── user_uploads/           # Staging folder for uploaded user privacy policy drafts
├── server/
│   ├── modules/
│   │   ├── llm.py                  # Core LangChain prompt/response pipeline
│   │   └── load_vector_store.py    # ETL: chunking + 768-dim Pinecone upsert logic
│   ├── routes/
│   │   ├── ask_question.py         # Audit query evaluation execution controller
│   │   └── upload_pdfs.py          # File ingestion router with error interceptors
│   ├── logger.py                   # System event tracking utility
│   ├── main.py                     # Uvicorn FastAPI server entry point
│   └── .env                        # API key tokens (Pinecone, Google AI Studio, Groq)
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.10+
- A [Pinecone](https://www.pinecone.io/) serverless index (768 dimensions)
- A Google AI Studio API key (for `gemini-embedding-001`)
- A [Groq](https://groq.com/) API key (for `llama3-70b-8192`)

### Installation

```bash
git clone https://github.com/<your-username>/privacyshield-rag.git
cd privacyshield-rag
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Environment Variables

Create a `server/.env` file:

```env
PINECONE_API_KEY=your_pinecone_key
PINECONE_INDEX_NAME=privacyshield-index
GOOGLE_API_KEY=your_google_ai_studio_key
GROQ_API_KEY=your_groq_key
```

### Ingest the Statutory Corpus

Load GDPR, CCPA, and DPDP source documents into Pinecone before running any audits:

```bash
python server/modules/load_vector_store.py --source data/storage/compliance_standards
```

### Run the Server

```bash
uvicorn server.main:app --reload
```

The API will be available at `http://localhost:8000`.

---

## API Reference

### `POST /upload_pdfs`
Uploads and stages a privacy policy PDF for auditing. Chunks and embeds the document into Pinecone.

**Request:** `multipart/form-data` with a PDF file.
**Response:** `202 Accepted` with a document reference ID, or `422` if the file fails validation.

### `POST /ask_question`
Runs a compliance audit query against the ingested policy and statutory corpus.

**Request body:**
```json
{
  "document_id": "string",
  "framework": "GDPR | CCPA | DPDP | ALL",
  "query": "Does the policy adequately disclose third-party data sharing?"
}
```

**Response body:**
```json
{
  "verdict": "OMISSION_RISK",
  "policy_excerpt": "string",
  "statutory_basis": {
    "framework": "GDPR",
    "article": "Article 13(1)(e)",
    "text": "string"
  },
  "explanation": "string"
}
```

---

## Compliance Frameworks

| Framework | Jurisdiction | Focus |
|---|---|---|
| **GDPR** | European Union | Lawful basis, data subject rights, cross-border transfer |
| **CCPA** | California, USA | Consumer disclosure, opt-out rights, data sale restrictions |
| **DPDP** | India | Consent management, data fiduciary obligations, breach notification |

---

## Roadmap

- [ ] Add support for HIPAA and PCI-DSS frameworks
- [ ] Confidence scoring per verdict
- [ ] Batch audit mode for multiple policy versions
- [ ] Web UI for non-technical compliance reviewers

---

## License

This project is licensed under the MIT License. See `LICENSE` for details.
