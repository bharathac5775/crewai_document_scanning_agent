from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.knowledge.source.pdf_knowledge_source import PDFKnowledgeSource

# Configure Gemma 4 via Ollama
llm = LLM(
    model="ollama/gemma4:E2B",
    base_url="http://localhost:11434",
)

# Knowledge sources - AIOps platform documentation
pdf_source = PDFKnowledgeSource(
    file_paths=["AIOps_Agentic_Self_Healing_Kubernetes_Platform_Documentation.pdf"]
)


@CrewBase
class CrewaiDocumentScanningAgent():
    """CrewAI Document Scanning Agent crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def document_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['document_analyst'],
            verbose=True,
            llm=llm,
        )

    @task
    def answer_question_task(self) -> Task:
        return Task(
            config=self.tasks_config['answer_question_task'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Document Scanning Agent crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            knowledge_sources=[pdf_source],
            embedder={
                "provider": "ollama",
                "config": {
                    "model_name": "nomic-embed-text",
                    "url": "http://localhost:11434",
                },
            },
        )
