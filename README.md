# CrewAI Document Scanning Agent

An AI agent that reads and answers questions about internal organization documents using CrewAI and Gemma 4 (via Ollama).

## Prerequisites

- Python >= 3.10, <= 3.13
- [Ollama](https://ollama.ai/) installed and running
- Gemma 4 model pulled: `ollama pull gemma4:E2B`

## Setup

```bash
python3 -m venv .aisandbox
source .aisandbox/bin/activate
pip install crewai[tools] uv ollama
crewai install
```

Pull the required Ollama models:

```bash
ollama pull gemma4:E2B
ollama pull nomic-embed-text
```

## Adding Documents

Place your organization's PDF documents in the `knowledge/` directory, then update the file paths in `src/crewai_document_scanning_agent/crew.py`:

```python
pdf_source = PDFKnowledgeSource(
    file_paths=["your_document.pdf"]
)
```

## Running

```bash
crewai run
```

Or modify the question in `src/crewai_document_scanning_agent/main.py`:

```python
inputs = {
    'question': 'Your question about the document here',
}
```

## Configuration

- **Agents**: `src/crewai_document_scanning_agent/config/agents.yaml`
- **Tasks**: `src/crewai_document_scanning_agent/config/tasks.yaml`
- **Crew logic**: `src/crewai_document_scanning_agent/crew.py`
- **LLM**: Configured to use `ollama/gemma4:E2B` at `http://localhost:11434`
