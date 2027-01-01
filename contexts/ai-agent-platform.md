# AI Agent Platform Project Context

## Scope

Use this context for a platform that runs LLM-based agents, tools, workflows, memory, and evaluations. Treat model output and tool input as untrusted.

## Recommended Architecture

- Separate control plane, agent runtime, model gateway, tool gateway, policy enforcement, state/memory, and evaluation/telemetry.
- Model workflows as bounded state transitions with budgets, deadlines, cancellation, and explicit human approval points.
- Isolate tenants and executions; grant tools scoped, short-lived capabilities.
- Version prompts, tools, models, policies, and evaluation datasets.
- Design for replay where safe, while preventing duplicate side effects.

## Folder Structure

```text
services/{control-plane,agent-runtime,model-gateway,tool-gateway}
packages/{agent-sdk,contracts,policy,observability,evaluation}
agents/<agent-name>/{prompt,tools,workflow,evals}
deploy/
docs/{architecture,runbooks,threat-models}
tests/{contract,integration,e2e,adversarial}
```

## Preferred Technologies

- Typed service contracts and durable workflow orchestration where needed
- OpenTelemetry-compatible traces, metrics, logs, and model/tool spans
- Policy engine or centralized authorization controls
- Queue/event infrastructure for asynchronous work
- Relational state store plus purpose-specific memory/vector storage
- Provider-neutral model gateway and reproducible evaluation harness

Choose languages and vendors according to repository and operational constraints.

## Coding Standards

- Use structured schemas for model and tool I/O with strict validation.
- Attach provenance, tenant, actor, correlation, policy, and version metadata.
- Make retries, idempotency, timeouts, rate limits, token/cost budgets, and cancellation explicit.
- Separate instructions from untrusted content and minimize context.
- Record consequential decisions without logging secrets or excessive user content.

## Testing Strategy

- Unit-test state transitions, policy decisions, parsers, and budget enforcement.
- Contract-test models, tools, and service interfaces.
- Run deterministic integration tests with fakes plus curated live-model evaluations.
- Measure task success, groundedness, safety, latency, cost, and regressions.
- Include prompt injection, data exfiltration, tool misuse, privilege escalation, loops, partial failure, and human-approval tests.

## Security Considerations

- Assume indirect prompt injection and malicious tool output.
- Enforce authorization outside the model and require approval for high-impact actions.
- Sandbox execution and restrict network, filesystem, credentials, and data by default.
- Isolate tenant memory; apply retention, deletion, encryption, and redaction controls.
- Maintain tool allowlists, audit trails, incident controls, and emergency disable switches.

## Deployment Approach

Deploy runtime and control-plane components independently, with immutable artifacts and versioned configuration. Use shadow evaluation, canaries, feature flags, per-agent/model rollback, quotas, circuit breakers, and continuous quality/safety monitoring.

## Useful Skills To Consult

- [Agent Design](../skills/agentic-ai/agent-design.md)
- [Tool Calling](../skills/agentic-ai/tool-calling.md)
- [Planning and Reflection](../skills/agentic-ai/planning-and-reflection.md)
- [Memory](../skills/agentic-ai/memory.md)
- [AI Security](../skills/ai-engineering/ai-security.md)
- [Evaluation](../skills/ai-engineering/evaluation.md)
- [Guardrails](../skills/ai-engineering/guardrails.md)
- [Prompt Injection](../skills/security/prompt-injection.md)
- [OpenTelemetry](../skills/platform-engineering/opentelemetry.md)
- [Site Reliability Engineering](../skills/platform-engineering/site-reliability-engineering.md)
- [AI Governance](../skills/engineering-leadership/ai-governance.md)
- [AI Adoption Strategy](../skills/engineering-leadership/ai-adoption-strategy.md)

## AI Assistant Prompts

```text
Apply the AI Agent Platform context to this workflow. Define states, tool contracts, authorization, human approval points, budgets, timeouts, idempotency, memory boundaries, observability, failure recovery, and offline/live evaluations. Treat model and tool content as untrusted and state residual risks.
```

```text
Threat-model this agent platform for prompt injection, cross-tenant data exposure, excessive agency, credential leakage, unsafe tool composition, replayed side effects, denial of wallet, and audit gaps. Map mitigations to enforcement points outside the model and to adversarial tests.
```

