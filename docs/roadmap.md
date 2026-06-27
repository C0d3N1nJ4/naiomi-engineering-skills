# Roadmap

This roadmap describes the intended evolution of `naiomi-engineering-skills`.

Dates and sequencing should be updated as the repository matures.

## Phase 1: Foundation

Goal: Establish the repository as a coherent, navigable knowledge base.

Planned work:

- create the initial folder structure
- define contribution guidelines
- document repository vision and structure
- add placeholder license
- establish naming conventions for documents
- add initial README guidance for humans and AI assistants

Success criteria:

- contributors understand where new material belongs
- assistants can infer how to use the repository at a high level
- repository boundaries are clear

## Phase 2: Core Engineering Guidance

Goal: Add the first reusable standards, checklists, and templates.

Planned work:

- create code review checklist
- create implementation planning template
- create architecture decision record template
- create testing standard
- create documentation standard
- create release readiness checklist

Success criteria:

- common engineering work has reusable starting points
- reviews become more consistent
- assistants can support planning and verification with less ad hoc prompting

## Phase 3: Assistant Context System

Goal: Make context reusable and predictable across AI coding tools.

Planned work:

- define context packet structure
- create project context template
- create reviewer context template
- create implementation context template
- document context freshness and ownership expectations

Success criteria:

- humans can provide assistants with compact, high-signal context
- context packets avoid secrets and stale assumptions
- assistants can choose relevant context by task type

## Phase 4: Tool Adapters

Goal: Translate shared guidance into formats expected by major AI coding assistants.

Planned work:

- add GitHub Copilot adapter
- add Claude adapter
- add Cursor adapter
- add Codex adapter
- add Spec Kit adapter
- define adapter maintenance expectations

Success criteria:

- shared guidance remains source-of-truth
- tool-specific files are generated or maintained consistently
- teams can adopt the repository without rewriting guidance for every assistant

## Phase 5: Examples and Playbooks

Goal: Show how the repository should be used in realistic work.

Planned work:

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

## Phase 6: Validation and Packaging

Goal: Add lightweight automation for consistency and distribution.

Planned work:

- validate required front matter where used
- check internal links
- detect misplaced documents
- generate adapter indexes
- generate repository catalog
- prepare release bundles

Success criteria:

- repository quality can be checked automatically
- consumers can discover documents by category
- adapter drift becomes easier to detect

## Phase 7: MCP Enablement

Goal: Support structured retrieval through Model Context Protocol.

Planned work:

- define MCP resource catalog
- map folders to resource types
- define metadata schema for discoverability
- prototype an MCP server
- expose selected standards, templates, checklists, and contexts as resources
- document client integration patterns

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
- curated skill packs for common engineering roles
- reusable diagrams that explain collaboration patterns between humans and assistants
