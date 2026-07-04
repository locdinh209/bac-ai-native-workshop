# Workshop: AI-Native SDLC for Logistics Data Analytics Pipelines

🔗 **Website Xem Hướng Dẫn Trực Tiếp**: [Mở Bản Đồ Thực Hành (Live Web App)](https://raw.githack.com/locdinh209/bac-ai-native-workshop/main/index.html)

Welcome! This repository contains the hands-on materials, mock datasets, and starter code for the **AI-Native SDLC for Data Analytics Pipelines Workshop**. 

This workshop is tailored for **Logistics Business Users, PMs, and Operations Analysts**. Its goal is to show you how to transition from fragmented, manual copy-paste prompting (e.g., using ChatGPT or Copilot in isolated tabs) into a **connected, automated, and secure software development lifecycle (SDLC)** powered by **NotebookLM**, **Google Colab**, and **Antigravity**.

---

## 🌟 The Paradigm Shift: From Copypasta to Connected Loop

Traditionally, business users use AI chatbots in silos:
1. Ask ChatGPT to explain some PDF rules.
2. Copy the code suggestion and paste it manually into a notebook.
3. When the notebook crashes or leaks credentials, copy-paste the error log back to the chatbot.
4. Repeat endlessly.

In this workshop, you will learn the **AI-Native SDLC** workflow:
*   **Step 1: Grounding Spec (NotebookLM)**: Ingest business rules and data models to create a zero-hallucination *Data Contract*.
*   **Step 2: Prototyping Sandbox (Google Colab)**: Validate logic in a safe, disposable environment using simulated data and Secrets Management.
*   **Step 3: Agentic Execution (Antigravity)**: Give rules and contracts to an autonomous AI Agent which refactors code, writes tests, patches security, and runs automated loops until it passes quality gates.
*   **Step 4: Giao thức MCP (Model Context Protocol)**: Connect the tools so the Agent automatically queries specs from NotebookLM and runs prototypes on Colab.

---

## 📁 Repository Structure

We partition the files by session so that you can navigate easily during class:

```text
├── README.md                          # This instruction manual
├── data/                              # Simulated dataset files
│   ├── shipment_feedback.csv          # Operational customer ratings and texts
│   └── client_usage.csv               # B2B client shipment volumes and account status
├── session2_notebooklm/               # Knowledge base materials for NotebookLM
│   ├── logistics_business_rules.md   # SLA delivery deadlines and churn parameters
│   └── data_dictionary.md             # Descriptions of table columns and constraints
├── session3_colab/                    # Prototyping sandbox
│   ├── run_test_env.ipynb             # [Pre-work] Check environment and test Colab Secrets
│   └── logistics_monolith_dirty.ipynb # [In-class] Mon monolithic prototype with bugs & security holes
└── session4_antigravity/              # AI Agent workspace
    ├── custom_instructions.txt        # Coding and security rules for the Agent
    └── schema_contract.md             # The target data contract generated in Session 2
```

---

## 🛠️ Setup Instructions (Pre-work)

Please complete these steps before the workshop starts:

1.  **Clone this Repository**:
    ```bash
    git clone https://github.com/locdinh209/bac-ai-native-workshop.git
    cd bac-ai-native-workshop
    ```
2.  **Verify Google Accounts**: Ensure you have active Google accounts to use Google Colab and NotebookLM.
3.  **Run Pre-work Notebook**:
    *   Upload `session3_colab/run_test_env.ipynb` to [Google Colab](https://colab.research.google.com/).
    *   Follow the instructions in the notebook to load libraries and test the **Colab Secrets Manager** (key icon).

---

## 📖 Session Outline

### 🕒 Session 1: Think about AI Today (30m)
*   **Topic**: The AI Autonomy Spectrum (Passive Chat → Assistive Copilot → Agentic Executer → Autonomous Producer).
*   **Concept**: Transitioning from copy-paste manual hacking to agentic workflows.

### 🕒 Session 2: Knowledge Base with NotebookLM (1.0h)
*   **Ingest**: Upload files in `session2_notebooklm/` to a new NotebookLM workspace.
*   **Activities**:
    1. Query NotebookLM to find conflicts between business SLA terms and database fields.
    2. Write a prompt to generate a structured Markdown **Data Contract** mapping column cleaning parameters.
    3. Generate a customized **Audio Overview** briefing focusing on SLA penalization risks.
    4. Run **Deep Research** on standard logistics KPIs.

### 🕒 Session 3: Coding Sandbox with Google Colab (1.5h)
*   **Ingest**: Open `session3_colab/logistics_monolith_dirty.ipynb` in Colab.
*   **Activities**:
    1. Run basic Pandas cleaning and keyword-based sentiment filters.
    2. Spot bugs: Notice how out-of-bounds ratings (`-99`) and NaNs distort CSAT and crash text parsing.
    3. **SQL Injection Exploitation Lab**: Run a simulated search cell. Pass `' OR '1'='1` to exploit string formatting and witness a data breach.
    4. **Memory Profiling**: Check RAM/VRAM resource usage and implement `gc.collect()`.
    5. **API Key Security**: Secure credentials using `google.colab.userdata`.

### 🕒 Session 4: Agentic AI with Antigravity (3.0h)
*   **Activities (Live Demo & Supervision)**:
    1. Define custom coding parameters in `custom_instructions.txt`.
    2. Command the Antigravity Agent to refactor the monolithic Colab script into modular modules (`ingestion.py`, `sentiment.py`, `cohorts.py`, `pipeline.py`).
    3. Run the **TDD Self-Correction Loop**: Watch the Agent write `pytest` suites, execute them, encounter error logs, and automatically self-correct the Python files until 100% of tests pass.
    4. Watch the Agent patch SQL injection holes and scrub customer PII.
    5. MCP Orchestration: The Agent queries NotebookLM to check if the code logic complies with business SLA policies.
