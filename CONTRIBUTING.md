# Contributing

Thank you for helping improve `naiomi-engineering-skills`.

This repository works best when contributions are practical, explicit, and easy for both humans and AI assistants to apply.

## Contribution Principles

- Prefer durable guidance over one-off advice.
- Make the intended audience clear.
- Keep documents focused on one job.
- Include examples when a rule or workflow could be interpreted in multiple ways.
- Avoid tool-specific language in shared guidance unless the document belongs in `adapters/`.
- Mark experimental ideas clearly.

## Document Expectations

Each substantial document should answer:

- What problem does this solve?
- Who should use it?
- When should it be used?
- What inputs are required?
- What output or decision should result?
- What should not be inferred from it?

## Folder Placement

Before adding a document, choose the narrowest appropriate folder:

- Use `standards/` for stable rules and conventions.
- Use `playbooks/` for repeatable procedures.
- Use `checklists/` for pass/fail or readiness review items.
- Use `templates/` for documents meant to be copied and filled in.
- Use `contexts/` for assistant-loadable background packets.
- Use `examples/` for illustrative completed artifacts.
- Use `adapters/` for tool-specific translations.
- Use `mcp/` for MCP schemas, resource definitions, and server integration notes.
- Use `docs/` for repository-level documentation.

If a document seems to fit everywhere, it is probably too broad.

## Writing Style

- Use clear headings.
- Prefer direct, operational language.
- Avoid unexplained acronyms.
- Separate requirements from recommendations.
- Include short examples instead of abstract explanations when possible.
- Keep assistant instructions explicit about priority and scope.

## Review Checklist

Before opening a pull request, confirm:

- The document belongs in the selected folder.
- The title and filename are specific.
- The content does not contradict existing standards.
- Tool-specific guidance is isolated to the relevant adapter.
- Examples are clearly labeled as examples.
- Any placeholder content is marked as such.
- Links are relative where possible.

## Versioning Guidance

Breaking changes to established standards, templates, or playbooks should explain:

- what changed
- why it changed
- who is affected
- how existing users should migrate

Small wording improvements do not need migration notes.

## Validation

Before submitting a change, run:

```bash
python scripts/check_required_sections.py
python scripts/validate_markdown.py
python scripts/generate_index.py --check
python scripts/generate_skill_registry.py --check
python -m unittest discover -s scripts/tests -v
python scripts/generate_agent_skills.py
python scripts/generate_agent_skills.py --check
python scripts/generate_agent_skills.py --list-packs
python scripts/generate_agent_skills.py --pack backend-engineer
python scripts/generate_agent_skills.py --pack backend-engineer --check
python scripts/evaluate_skill_discovery.py
```

Regenerate the registry with `python scripts/generate_skill_registry.py` after changing skill metadata or adding, removing, or renaming a skill. Commit the generated registry along with its source changes.

Maintain role packs in `skills/packs.json`; use unique, existing registry IDs in the intended order. Remove or migrate a pack member when renaming its skill. Keep role packs focused and validate all references through the generator tests.

When changing skill discovery or adding/removing skills, run the [evaluation benchmark](evaluations/README.md). Review misses and document any label or gate changes.

Run the MCP tests when changing indexed content, search behavior, loaders, tool contracts, or server packaging. See the [MCP development guide](mcp/README.md#development).

## Related Documents

- [Repository workflow](README.md#end-to-end-workflow)
- [Knowledge Base Index](INDEX.md)
- [Skill Writing Standard](standards/skill-writing-standard.md)
