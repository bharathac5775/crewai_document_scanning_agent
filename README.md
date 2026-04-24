# CrewAI Internal Document Scanning Agent

An AI-powered agent that reads and answers questions about internal organization documents using [CrewAI](https://www.crewai.com/) and [Gemma 4](https://ollama.com/library/gemma4) running locally via [Ollama](https://ollama.ai/). All processing happens 100% locally — no external API keys required.

## About CrewAI

[CrewAI](https://www.crewai.com/) is an open-source framework for building and orchestrating AI agents. It allows you to define specialized agents with roles, goals, and backstories, assign them tasks, and let them collaborate in a structured workflow. CrewAI supports knowledge sources (PDFs, CSVs, text files) that agents can query using RAG (Retrieval-Augmented Generation), making it ideal for building document Q&A systems.

## About This Project

This project implements a **Document Scanning Agent** that:

- Ingests internal organization PDF documents as knowledge sources
- Uses local LLM (Gemma 4 via Ollama) for reasoning and answering
- Uses local embedding model (nomic-embed-text via Ollama) for document indexing
- Answers user questions based solely on the document content
- Runs entirely on your local machine with no data sent to external services

## Prerequisites

- **Python** >= 3.10, <= 3.13
- **[Ollama](https://ollama.ai/)** installed and running
- **macOS / Linux** (Windows via WSL)

## Project Structure

```
crewai_document_scanning_agent/
├── knowledge/                          # Place your PDF documents here
│   └── *.pdf
├── src/crewai_document_scanning_agent/
│   ├── config/
│   │   ├── agents.yaml                 # Agent role, goal, and backstory
│   │   └── tasks.yaml                  # Task description and expected output
│   ├── __init__.py
│   ├── crew.py                         # Crew definition, LLM, embedder, knowledge config
│   └── main.py                         # Entry point (run, train, replay, test)
├── .env                                # Ollama environment configuration
├── .gitignore
├── pyproject.toml                      # Project metadata and dependencies
└── README.md
```

## Installation

### Step 1: Create and Activate Virtual Environment

```bash
python3 -m venv .aisandbox
source .aisandbox/bin/activate
```

### Step 2: Install CrewAI

```bash
pip install crewai[tools] uv ollama
```

### Step 3: Create the Crew Project (already done — for reference)

This command scaffolds the project directory structure:

```bash
crewai create crew crewai_document_scanning_agent
```

This generates:

```
crewai_document_scanning_agent/
├── src/crewai_document_scanning_agent/
│   ├── config/
│   │   ├── agents.yaml
│   │   └── tasks.yaml
│   ├── __init__.py
│   ├── crew.py
│   └── main.py
├── pyproject.toml
└── README.md
```

### Step 4: Install Project Dependencies

```bash
crewai install
```

This uses `uv` to resolve and install all dependencies defined in `pyproject.toml` into a `.venv` directory.

### Step 5: Pull Ollama Models

Pull the LLM model (for reasoning and answering):

```bash
ollama pull gemma4:E2B
```

Pull the embedding model (for document indexing and retrieval):

```bash
ollama pull nomic-embed-text
```

Verify both models are available:

```bash
ollama list
```

### Step 6: Configure Environment

Create a `.env` file in the project root:

```env
# Ollama Configuration (no API key needed for local Ollama)
OPENAI_API_KEY=NA
OPENAI_API_BASE=http://localhost:11434/v1
OLLAMA_API_BASE=http://localhost:11434
```

**Why two API URLs?** Ollama exposes two API formats on the same server:

| Variable | URL | Used By | Purpose |
|----------|-----|---------|---------|
| `OPENAI_API_BASE` | `http://localhost:11434/v1` | CrewAI / LiteLLM | LLM chat completions (Gemma 4) via OpenAI-compatible `/v1` endpoint |
| `OLLAMA_API_BASE` | `http://localhost:11434` | Ollama embedder / ChromaDB | Document embeddings (nomic-embed-text) via Ollama's native API |

Both point to the same local Ollama instance — different libraries just need different API formats.

> **Important:** Do NOT add `OLLAMA_MODEL` to `.env` — it interferes with the embedding model configuration due to CrewAI's internal environment variable resolution.

## Adding Your Documents

1. Place your PDF files in the `knowledge/` directory
2. Update the file paths in `src/crewai_document_scanning_agent/crew.py`:

```python
pdf_source = PDFKnowledgeSource(
    file_paths=["your_document.pdf"]
)
```

You can add multiple documents:

```python
pdf_source = PDFKnowledgeSource(
    file_paths=["doc1.pdf", "doc2.pdf", "policy_manual.pdf"]
)
```

## Configuration

### LLM Configuration (`crew.py`)

The LLM is configured to use Gemma 4 via Ollama:

```python
llm = LLM(
    model="ollama/gemma4:E2B",
    base_url="http://localhost:11434",
)
```

### Embedder Configuration (`crew.py`)

The embedder uses `nomic-embed-text` via Ollama for document indexing:

```python
embedder={
    "provider": "ollama",
    "config": {
        "model_name": "nomic-embed-text",
        "url": "http://localhost:11434",
    },
}
```

### Agent Configuration (`config/agents.yaml`)

Define the agent's role, goal, and backstory to match your document domain:

```yaml
document_analyst:
  role: >
    Your Agent Role Here
  goal: >
    What the agent should accomplish
  backstory: >
    Background context that helps the agent perform better
```

### Task Configuration (`config/tasks.yaml`)

Define what the agent should do with user questions:

```yaml
answer_question_task:
  description: >
    Answer the user question using the documentation.
    Question: {question}
  expected_output: >
    A clear, accurate answer based on the documentation.
  agent: document_analyst
```

## Running

Make sure the virtual environment is activated and Ollama is running:

```bash
source .aisandbox/bin/activate
crewai run
```

You will be prompted to type your question, and the agent will answer based on the document content.

## Other Commands

| Command | Description |
|---------|-------------|
| `crewai run` | Run the agent and ask a question interactively |
| `crewai train <n_iterations> <filename>` | Train the crew for n iterations |
| `crewai replay <task_id>` | Replay a specific task execution |
| `crewai test <n_iterations> <model_name>` | Test crew execution |

## Architecture

![Architecture](result/architecture.png)

## How It Works

1. **PDF Ingestion** — Your PDF documents are loaded from the `knowledge/` directory
2. **Embedding** — Document content is split into chunks and embedded using `nomic-embed-text` via Ollama, stored in a local ChromaDB vector database
3. **Question Input** — User types a question at the prompt
4. **Knowledge Retrieval** — Relevant document chunks are retrieved using vector similarity search
5. **LLM Reasoning** — Gemma 4 receives the question along with retrieved context and generates an answer
6. **Output** — The agent returns a comprehensive answer based on the document content

## Results

### Crew Execution — Task, Knowledge Retrieval & Gemma 4 Agent Started
![Crew Execution](result/crewai%20Exection-Task-Knowledge_retrieval%20and%20gemma%204%20agent%20started.png)

### Agent Final Answer
![Agent Final Answer](result/Agents%20final%20answer.png)

### Task Completion & Crew Output
![Task Completion and Crew Output](result/Task%20compltion%20and%20crew%20output.png)

## Tech Stack

| Component | Technology |
|-----------|------------|
| Agent Framework | [CrewAI](https://www.crewai.com/) |
| LLM | [Gemma 4](https://ollama.com/library/gemma4) via Ollama |
| Embedding Model | [nomic-embed-text](https://ollama.com/library/nomic-embed-text) via Ollama |
| Vector Store | ChromaDB (local, automatic) |
| Package Manager | [uv](https://docs.astral.sh/uv/) |
| Runtime | Python 3.10–3.13 |
