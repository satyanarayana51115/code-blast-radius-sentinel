# 💥 Code Blast Radius Sentinel

**Zero-LLM Deterministic AST & Directed Graph Change-Impact Auditor for CI/CD Pipelines**

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-10b981?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-d4af37?style=for-the-badge&logo=fastapi&logoColor=black)](https://fastapi.tiangolo.com)
[![Pytest](https://img.shields.io/badge/Pytest-4%20Passed-10b981?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Telemetry-d4af37?style=for-the-badge&logo=streamlit&logoColor=black)](https://streamlit.io)

## 🎯 Why This Sentinel Exists

In enterprise codebases, a single modification in a core utility (such as `db_connector.py`) silently breaks downstream services and API gateways. Running the entire test suite on every commit wastes CI minutes, while guessing which tests to run causes production regressions.

**Code Blast Radius Sentinel** parses Python source files using the native **`ast` (Abstract Syntax Tree)** module, builds a directed dependency graph with **`networkx`**, and calculates the exact **1-Hop Direct Impact**, **Multi-Hop Transitive Ripple**, **Blast Radius %**, and **Targeted Regression Test Plan**—with **zero LLM token costs**.

---

## 📊 Telemetry Dashboard & Risk Tier Proofs

### 1. Critical Blast Radius (`sample_repo.db_connector` — 100.0% Impact)
![Critical Blast Radius](assets/blast_critical.png)

### 2. Medium Blast Radius (`sample_repo.pricing_engine` — 50.0% Impact)
![Medium Blast Radius](assets/blast_medium.png)

### 3. Low Blast Radius (`sample_repo.api_gateway` — 0.0% Impact)
![Low Blast Radius](assets/blast_low.png)

---

## 🧪 Automated SDET Pytest Verification

### Terminal Execution (`pytest -v`)
![Pytest Terminal Proof](assets/pytest_terminal.png)

### Self-Contained HTML Audit Report (`blast_radius_audit_report.html`)
![Pytest HTML Report](assets/pytest_html_report.png)

---

## 🏗️ Architecture & Risk Tiers

### 📂 Project Folder Structure
```text
code-blast-radius-sentinel/
├── assets/                     # Streamlit UI & Pytest audit proof screenshots
├── sample_repo/                # Target enterprise codebase under audit
│   ├── db_connector.py         # Core DB layer (CRITICAL blast tier)
│   ├── auth_service.py         # Token verification (MEDIUM blast tier)
│   ├── pricing_engine.py       # Pricing rules engine (MEDIUM blast tier)
│   ├── order_processor.py      # Order orchestration (LOW blast tier)
│   └── api_gateway.py          # Edge checkout handler (LOW blast tier)
├── src/                        # Core Sentinel Engine & FastAPI
│   ├── blast_engine.py         # Python AST parser + NetworkX DiGraph analyzer
│   └── main.py                 # FastAPI endpoints (/health, /modules, /simulate-change)
├── tests/                      # Automated SDET Pytest suite
│   └── test_blast_radius.py    # 4 deterministic blast-tier & 404 verification tests
├── dashboard.py                # Streamlit Dark-Mode Telemetry Dashboard
├── pytest.ini                  # Pytest configuration & HTML report settings
├── requirements.txt            # Pinned Python dependencies
├── .gitattributes              # Clean Python language repo classification
└── README.md                   # Project documentation
```

## 🚦 Risk Tier Classification

* **CRITICAL (`>= 70%` Blast Radius):** Core infrastructure or shared database connectors. Requires full downstream regression execution.

* **MEDIUM (`30% - 69%` Blast Radius):** Mid-tier domain engines (`pricing_engine.py`, `auth_service.py`).

* **LOW (`< 30%` Blast Radius):** Edge handlers or leaf modules (`api_gateway.py`).

---

## ⚡ Quick Start


```bash
# 1. Create & activate virtual environment
python -m venv .venv
.venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run automated SDET verification suite
pytest

# 4. Launch FastAPI Sentinel server
uvicorn src.main:app --reload

# 5. Launch Streamlit Telemetry Dashboard
streamlit run dashboard.py
```

## 👨‍💻 Author

**Manepalli Satyanarayana** (`@satyanarayana51115`)  
AI Automation & SDET Quality Engineering Portfolio  

1. **Live Portfolio Link:** https://satyanarayana51115.github.io/satya-automation-portfolio/

2. **GitHub Repository Link:** https://github.com/satyanarayana51115/code-blast-radius-sentinel

3. **GitHub Profile Link:** https://github.com/satyanarayana51115
