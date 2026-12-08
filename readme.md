# Building in Public — AI Agent Harness

**Learning AI Engineering by building, experimenting and understanding what happens under the hood.**

## About this project

This repository documents my hands-on journey into AI Engineering.

Rather than starting with existing agent frameworks such as LangChain or CrewAI, I started by building an AI agent from scratch using Python and a locally running LLM to understand the fundamental engineering concepts behind AI agents.

The goal is not to build a single production-ready product or follow a rigid roadmap. Instead, this repository serves as an experimentation playground where I explore new AI concepts, implement them, apply them to practical problems and learn from both successes and failures.

The project will evolve naturally as I discover new technologies, architectures and interesting use cases.

## Objectives

- Understand how AI agents work internally.
- Build a reusable agent harness from scratch.
- Explore AI Engineering through practical implementations.
- Experiment with different approaches and architectures.
- Understand the limitations of LLMs and autonomous agents.
- Document experiments, failures, discoveries and lessons learned.
- Share my learning journey with the developer community.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and agent harness |
| Ollama | Local LLM inference |
| Qwen 3.5 | Language model |
| Playwright | Browser automation |
| Pydantic | Deterministic argument validation |
| pypdf | PDF document processing |
| Git | Version control and experiment history |

The current implementation runs locally without requiring paid LLM APIs.

## What We Have Built So Far

### Experiment 1 — Building an AI Agent from Scratch

Implemented a basic autonomous browser agent without using an agent framework.

The agent receives natural language instructions and independently decides which available tools to execute.

**Capabilities:**

- Navigate to websites.
- Scroll through webpages.
- Capture screenshots.
- Execute multiple actions autonomously.

**Concepts explored:**

- LLM communication
- Function calling and tool schemas
- Function registries
- Dynamic function dispatching
- Conversation history
- Tool execution feedback
- Agent execution loops

### Experiment 2 — Making the Agent More Reliable

Introduced basic reliability mechanisms to prevent the harness from blindly trusting the LLM.

**Concepts explored:**

- System prompt engineering
- Maximum iteration limits
- Unknown tool handling
- Exception handling
- Agent-driven error recovery
- Deterministic argument validation using Pydantic
- Fail-closed execution

During these experiments, I observed hallucinated action confirmations, successful recovery from simulated failures and repeated unsuccessful tool requests.

These experiments helped me understand the difference between probabilistic LLM behaviour and deterministic application logic.

### Experiment 3 — Autonomous Candidate–Job Matching Agent

Repurposed the existing browser agent harness into a document analysis agent.

The agent receives a collection of candidate CVs and job descriptions in PDF format. It independently discovers and reads the documents using available tools and generates an evidence-based comparison report.

**New tools:**

- `list_pdfs()` — Discover available PDF documents.
- `read_pdf()` — Extract document content while preserving page numbers.

**Concepts explored:**

- PDF document processing
- Autonomous document discovery
- Semantic reasoning
- Domain-specific system prompts
- Evidence-grounded responses
- Reusing an existing agent harness across different domains

This is a learning demonstration intended to support human review, not an automated hiring decision system.

## Agent Architecture

The fundamental architecture remains intentionally simple:

```text
             User Instruction
                    |
                    v
              Local LLM
                    |
                    v
           Tool Call Requested
                    |
                    v
            Agent Harness
                    |
                    v
          Argument Validation
                    |
                    v
             Tool Execution
                    |
                    v
              Tool Result
                    |
                    v
        Update Conversation History
                    |
                    v
           Return to the LLM
                    |
                    v
             Final Response
```

The LLM decides which actions to request. The harness is responsible for validating and executing those actions, maintaining context and returning execution results.

## Project Structure

```text
buildInPublicAIHarness/
├── main.py
├── llm.py
├── browser_tools.py
├── document_tools.py
├── tool_schemas.py
├── validators.py
├── prompts.py
├── candidates/
├── jobs/
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Agent execution loop and orchestration |
| `llm.py` | Communication with the local LLM |
| `browser_tools.py` | Browser automation capabilities |
| `document_tools.py` | PDF discovery and text extraction |
| `tool_schemas.py` | Tool definitions provided to the LLM |
| `validators.py` | Deterministic tool argument validation |
| `prompts.py` | Agent-specific system instructions |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/adityaamalik/buildInPublicAIHarness.git
cd buildInPublicAIHarness
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the local LLM

Install [Ollama](https://ollama.com/) and download the model:

```bash
ollama pull qwen3.5:latest
```

Verify that the model is available:

```bash
ollama list
```

Ensure Ollama is running before executing the application.

### 5. Install Playwright browsers

Required if you want to experiment with browser automation.

```bash
python -m playwright install chromium
```

### 6. Prepare sample documents

For the candidate–job matching experiment, create the following directories:

```bash
mkdir -p candidates jobs
```

Place synthetic candidate CVs inside `candidates/` and a sample job description inside `jobs/`.

### 7. Run the agent

```bash
python3 main.py
```

The current experiment generates a document comparison report in the terminal.

You can modify the user instruction in `main.py` to experiment with different objectives.

## AI Engineering Learning Progress

### Concepts explored

- [x] Local LLM inference
- [x] LLM communication
- [x] Function calling
- [x] Tool schemas
- [x] Agent execution loops
- [x] Conversation history
- [x] System prompt engineering
- [x] Tool argument validation
- [x] Agent-driven error recovery
- [x] Autonomous tool selection
- [x] Document processing
- [x] Semantic reasoning over documents

### Concepts I would like to explore

- [ ] Structured LLM outputs
- [ ] Embeddings and similarity search
- [ ] Vector databases
- [ ] Retrieval Augmented Generation (RAG)
- [ ] Hybrid search and reranking
- [ ] Short-term and long-term agent memory
- [ ] Context engineering
- [ ] Multimodal AI and vision models
- [ ] Autonomous planning and reasoning
- [ ] Model Context Protocol (MCP)
- [ ] Agent skills
- [ ] Multi-agent architectures
- [ ] LLM and agent evaluations
- [ ] LLM observability
- [ ] Model benchmarking
- [ ] Fine-tuning and LoRA
- [ ] AI application deployment

This is a collection of learning interests, not a fixed roadmap. New topics and experiments will be introduced as the project evolves.

## Development Philosophy

This project follows a few simple principles:

**Learn by building.** Understand concepts through actual implementation rather than theory alone.

**Understand before abstracting.** Explore how things work internally before relying on higher-level frameworks.

**Experiment rather than assume.** Test different approaches and observe actual model behaviour.

**Build first, improve when necessary.** Prioritize working capabilities over unnecessary architectural complexity.

**Embrace failures.** Unexpected behaviour, hallucinations and failed experiments are valuable learning opportunities.

**Stay curious.** The project can change direction whenever a new idea provides an interesting learning opportunity.

## Building in Public

Alongside this repository, I publish technical articles on DEV Community documenting my learning journey.

These articles cover implementation details, architectural decisions, Python concepts, experimental results and mistakes encountered along the way.

The intention is to share not just what works, but also why it works, where it fails and what I learned from the experience.

## Limitations

This repository is an experimental learning project, not production-ready software.

LLM responses are probabilistic, agent behaviour may vary between executions, and generated outputs require verification. The recruitment experiment should use synthetic data and does not make automated hiring decisions.

## Useful Resources

- [Ollama](https://ollama.com/)
- [Ollama Python Library](https://github.com/ollama/ollama-python)
- [Ollama Tool Calling Documentation](https://docs.ollama.com/capabilities/tool-calling)
- [Playwright Python Documentation](https://playwright.dev/python/docs/intro)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [pypdf Documentation](https://pypdf.readthedocs.io/)
- [Python Documentation](https://docs.python.org/3/)

---

**The codebase is the laboratory. The learning is the goal.**

One concept, one experiment, one discovery at a time.
