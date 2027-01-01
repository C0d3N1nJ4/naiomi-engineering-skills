# Roadmap

This roadmap describes the delivered baseline and intended evolution of `naiomi-engineering-skills`. “Baseline delivered” means the capability exists and remains subject to maintenance; unchecked items are candidate next work rather than commitments.

## Phase 1: Foundation — Baseline Delivered

Goal: Establish the repository as a coherent, navigable knowledge base.

Delivered:

- create the initial folder structure
- define contribution guidelines
- document repository vision and structure
- add repository license
- establish naming conventions for documents
- add initial README guidance for humans and AI assistants

Success criteria:

- contributors understand where new material belongs
- assistants can infer how to use the repository at a high level
- repository boundaries are clear

## Phase 2: Core Engineering Guidance — In Progress

Goal: Add the first reusable standards, checklists, and templates.

Delivered baseline:

- create code review checklist
- create implementation planning template
- create architecture decision record template
- create release readiness checklist
- add dedicated testing and distributed systems skills covering containerized testing, browser/API testing, contracts, mutation testing, outbox, sagas, distributed transactions and caching
- add platform engineering skills for containers, Kubernetes, Terraform, CI/CD, GitOps, Google Cloud, OpenTelemetry and SRE
- add Kotlin, Python, TypeScript, JavaScript and frontend engineering guidance including SvelteKit, React and accessibility
- add data engineering guidance including PostgreSQL, SQL optimization, migrations, Redis, Kafka, modelling, pipelines and data quality
- add engineering leadership guidance for staff-level strategy, governance, debt, delivery metrics, developer experience and responsible AI adoption

Next candidates:

- add dedicated testing and documentation standards where skills do not already cover the need

Success criteria:

- common engineering work has reusable starting points
- reviews become more consistent
- assistants can support planning and verification with less ad hoc prompting

## Phase 3: Assistant Context System — Baseline Delivered

Goal: Make context reusable and predictable across AI coding tools.

Delivered:

- define a consistent project-context structure
- create project contexts spanning application, platform, and integration work
- document precedence, adaptation, security, testing, deployment, and assistant prompts
- expose context metadata and full context retrieval through MCP

Success criteria:

- humans can provide assistants with compact, high-signal context
- context packets avoid secrets and stale assumptions
- assistants can choose relevant context by task type

## Phase 4: Tool Adapters — Baseline Delivered

Goal: Translate shared guidance into formats expected by major AI coding assistants.

Delivered:

- add GitHub Copilot adapter
- add Claude adapter
- add Cursor adapter
- add Codex adapter
- add VS Code and generic adapters
- add Spec Kit guidance consumed through shared adapters and MCP
- define adapter maintenance expectations

Success criteria:

- shared guidance remains source-of-truth
- tool-specific files are generated or maintained consistently
- teams can adopt the repository without rewriting guidance for every assistant

## Phase 5: Examples and Playbooks — In Progress

Goal: Show how the repository should be used in realistic work.

Delivered:

- add practical Spring Boot, hexagonal architecture, RAG, agent, CI, Kubernetes, and Terraform examples
- add reusable Mermaid templates

Next candidates:

- add sample architecture decision record
- add sample implementation plan
- add sample pull request review
- add dependency upgrade playbook
- add large refactor playbook
- add incident response playbook

Success criteria:

- contributors can learn by comparison
- assistants can mirror high-quality examples
- playbooks reduce ambiguity during recurring work

## Phase 6: Validation and Packaging — Baseline Delivered

Goal: Add lightweight automation for consistency and distribution.

Delivered:

- validate required skill sections, titles, content, and internal links
- check internal links
- document folder-placement rules and validate required skill placement
- generate repository catalog and machine-readable skill registry
- export native Agent Skills packages and verify them in CI
- define curated role-based skill packs, including frontend, data and staff engineering, and support selective export

Next candidates:

- validate assistant-specific adapter schemas
- prepare versioned release bundles

Success criteria:

- repository quality can be checked automatically
- consumers can discover documents by category
- adapter drift becomes easier to detect

## Phase 7: MCP Enablement — Keyword Baseline Delivered

Goal: Support structured retrieval through Model Context Protocol.

Delivered:

- map folders to resource types
- define document metadata for discoverability
- implement a read-only Python FastMCP server
- expose skills, templates, checklists, playbooks, contexts, curated skill packs, and Spec Kit guidance as tools
- document client integration patterns
- rank task-based recommendations using canonical metadata, explicit project-context links and optional role-pack scope
- benchmark retrieval against versioned labelled datasets with regression gates and CI scorecards

Next candidates:

- extend evaluation with independent holdout cases and live-model skill-adherence rubrics
- add evaluated semantic or hybrid search with deterministic keyword fallback
- add release and compatibility testing across supported MCP clients

Success criteria:

- MCP clients can discover relevant resources
- assistant tools can retrieve guidance on demand
- humans can maintain the repository without manually curating every tool context

## Long-Term Direction

The repository should become a stable, portable engineering knowledge layer.

Long-term improvements may include:

- semantic indexing of guidance by task type
- generated adapter files from canonical source documents
- compatibility tests for assistant-specific instruction formats
- versioned knowledge bundles
- expand curated skill packs as new engineering domains are added
- reusable diagrams that explain collaboration patterns between humans and assistants

## Related Documents

- [Repository README](../README.md)
- [Repository Vision](repository-vision.md)
- [Knowledge Base Index](../INDEX.md)
