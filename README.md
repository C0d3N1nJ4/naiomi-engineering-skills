# naiomi-engineering-skills

`naiomi-engineering-skills` is a reusable engineering knowledge base for software engineers and AI coding assistants.

Rather than relying on generic AI responses, this repository provides curated engineering knowledge, standards, templates, checklists, workflows, and project contexts that help produce consistent, high-quality software across projects.

It is designed to work with tools such as:

* GitHub Copilot
* Claude Code
* Claude Desktop
* Cursor
* Codex
* Gemini CLI
* Spec Kit
* MCP-compatible assistants

The repository is **not** a software library. It is a version-controlled engineering playbook that can be shared across projects and teams.

---

## Repository Structure

| Directory     | Purpose                                                                                                   |
| ------------- | --------------------------------------------------------------------------------------------------------- |
| `skills/`     | Reusable engineering guidance, patterns, and best practices.                                              |
| `evaluations/` | Versioned evaluation datasets and guidance for measuring retrieval quality.                              |
| `contexts/`   | Project-specific context that tailors guidance for different application types.                           |
| `templates/`  | Reusable templates for specifications, ADRs, RFCs, implementation plans, and other engineering documents. |
| `checklists/` | Review, testing, security, production, and release checklists.                                            |
| `examples/`   | Practical examples showing how the guidance is applied.                                                   |
| `playbooks/`  | Step-by-step engineering workflows for common tasks.                                                      |
| `diagrams/`   | Reusable Mermaid diagrams and architecture templates.                                                     |
| `standards/`  | Engineering standards and repository conventions.                                                         |
| `workflows/`  | Software delivery and engineering process documentation.                                                  |
| `adapters/`   | Configuration and instructions for AI coding assistants.                                                  |
| `mcp/`        | Python FastMCP server exposing this repository through the Model Context Protocol.                        |
| `scripts/`    | Repository validation and automation utilities.                                                           |

---

## Getting Started

You can begin using this repository immediately—an MCP server is **not required**.

### 1. Clone beside your project

```text
Development/
├── naiomi-engineering-skills/
└── my-project/
```

Open both folders in the same VS Code workspace so your AI assistant can reference both repositories.

### 2. Choose a project context

Start with the closest project context under `contexts/`.

Examples include:

* Spring Boot API
* Java Library
* RAG System
* Android Compose App
* Enterprise Integration

Project contexts provide architecture, technology, testing, and deployment guidance specific to that type of application. With MCP, discover contexts using `list_documents(collection="contexts")` and retrieve the selected document using `get_context`.

### 3. Load the relevant skills

Select only the engineering guidance needed for your task.

Examples:

* Architecture
* API Design
* Security
* Testing
* Java
* Spring Boot
* AI Engineering

### 4. Use the templates

Generate structured engineering artifacts using the templates provided.

Examples include:

* Feature Specifications
* Architecture Decision Records
* RFCs
* Implementation Plans
* Technical Designs
* User Stories

### 5. Validate your work

Before completing work, apply the relevant checklists for:

* Code Review
* Architecture Review
* Security Review
* Production Readiness
* Release Readiness

---

## End-to-End Workflow

A typical workflow looks like this:

```text
Choose Project Context
        │
        ▼
Load Relevant Skills
        │
        ▼
Generate Specification
        │
        ▼
Create Implementation Plan
        │
        ▼
Implement
        │
        ▼
Validate with Checklists
        │
        ▼
Review and Deliver
```

---

## Using with AI Assistants

This repository is designed to provide engineering context to AI coding assistants.

When working with an assistant:

1. Select the appropriate project context.
2. Reference the relevant engineering skills.
3. Use the provided templates when generating structured documents.
4. Apply the appropriate checklists before considering work complete.

Example prompt:

> Using the Spring Boot project context, the Hexagonal Architecture skill, and the Testing Strategy skill, generate a feature specification for this requirement.

---

## Native Agent Skills

For assistants supporting the [Agent Skills specification](https://agentskills.io/specification), generate portable skill packages without an MCP server:

```bash
python scripts/generate_agent_skills.py
```

The generated folders in `dist/agent-skills/` each contain a `SKILL.md` manifest, the full original guidance, and the repository license. Choose the folders relevant to your project and copy them into the assistant's supported skills directory. See the [adapter guide](adapters/README.md#native-agent-skills) for installation examples.

Generated packages are not checked into Git. Edit the canonical Markdown under `skills/`, regenerate the registry when metadata changes, and export again.

## Curated skill packs

Choose a role-specific starting point rather than installing every skill.

| Pack ID | Focus |
| --- | --- |
| `software-architect` | Domain modelling, architectural decisions, integration and design risks |
| `backend-engineer` | Java, Spring Boot, Kotlin, Python, REST APIs and reliable services |
| `ai-engineer` | Agents, MCP, RAG, evaluation and AI security |
| `quality-engineer` | Acceptance criteria, testing strategy, quality gates and evidence |
| `platform-engineer` | Configuration, observability, delivery and operational security |
| `security-engineer` | Threat modelling, identity, secure APIs and AI security |
| `frontend-engineer` | TypeScript, JavaScript, SvelteKit, React, accessibility and browser testing |
| `data-engineer` | PostgreSQL, SQL, Redis, Kafka, data modelling, pipelines and data quality |
| `staff-engineer` | Technical strategy, architecture governance, cross-team leadership, delivery improvement and AI adoption |

```bash
python scripts/generate_agent_skills.py --list-packs
python scripts/generate_agent_skills.py --pack backend-engineer
```

The example exports only the backend pack into `dist/agent-skill-packs/backend-engineer/`. Copy the relevant skill folders to your assistant's skills directory. The [pack catalog](skills/packs.json) defines the ordered skill IDs; packs can overlap intentionally and do not replace project context. The platform pack includes dedicated Docker, Kubernetes, Terraform, GitHub Actions, GitOps, Google Cloud, OpenTelemetry and site reliability engineering guidance.

With MCP, use `list_skill_packs` and `get_skill_pack`, then load relevant skills by the returned paths.

## MCP Server

The repository includes a **read-only FastMCP server** that exposes the engineering knowledge base to compatible AI assistants.

The MCP server provides:

* Engineering skills
* Templates
* Checklists
* Playbooks
* Project contexts
* Spec Kit guidance

Current features include:

* Twelve MCP tools, including project context, curated packs and task-based skill recommendations
* Markdown-only keyword search
* Read-only access
* Path traversal protection
* Claude Desktop and VS Code configurations
* Python package with console entry point
* Automated MCP regression tests

### Discover relevant skills

Use `recommend_skills` for a requirement rather than manually choosing a list of skills. For example, recommend skills for implementing idempotent payments in a Spring Boot API. Optionally select the project context and a role pack. The response includes ranked source paths, matched task terms, usage boundaries and any context boost.

The recommendation engine runs locally without a model provider. See the [MCP guide](mcp/README.md#task-based-recommendations) for invocation and limitations.

### Running the MCP Server

Create a virtual environment and install the package:

```bash
python -m venv mcp/.venv
mcp/.venv/bin/python -m pip install ./mcp
```

Start the server:

```bash
NAIOMI_SKILLS_ROOT="$PWD" \
mcp/.venv/bin/naiomi-engineering-skills-mcp
```

> **Note**
>
> When using the packaged MCP server directly, `NAIOMI_SKILLS_ROOT` must point to the root of this repository so the server can locate the Markdown knowledge base.
>
> The supplied MCP adapter examples include both the executable and knowledge-base root settings. Replace the path placeholders with the actual absolute paths to your knowledge-base checkout.

See `mcp/README.md` for complete setup instructions.

---

## Validation

Validate the repository using:

```bash
python scripts/check_required_sections.py
python scripts/validate_markdown.py
```

Generate the human-readable index and machine-readable skill registry:

```bash
python scripts/generate_index.py
python scripts/generate_skill_registry.py
```

The [skill registry](skills/registry.json) contains stable skill IDs, categories, canonical source paths, titles, descriptions, and usage boundaries. It is generated from the Markdown skills and checked for drift in CI; do not edit it manually.

---

## Skill discovery evaluation

Run the versioned offline benchmark to measure recommendation relevance and detect regressions:

```bash
python scripts/evaluate_skill_discovery.py
```

The evaluator produces JSON and Markdown reports and enforces minimum relevance and abstention thresholds in CI. See the [evaluation guide](evaluations/README.md) for the dataset, metrics, and how to add cases.

## Contributing

When contributing:

* Keep documents focused and reusable.
* Follow the Skill Writing Standard.
* Use the provided templates.
* Update related links where appropriate.
* Run the validation scripts before submitting changes.

---

## License

See the [LICENSE](LICENSE) file for licensing information.
