# SOLID Principles Skill

## Purpose

Help humans and AI coding assistants apply SOLID principles pragmatically when designing, reviewing, or refactoring object-oriented code.

This skill is especially useful in Java systems where classes, interfaces, dependency injection, and service boundaries can either clarify design or create unnecessary abstraction.

## When To Use This

Use this skill when:

- designing or reviewing Java classes and interfaces
- refactoring classes with too many responsibilities
- evaluating whether an abstraction is useful
- introducing dependency injection or polymorphism
- reviewing code that is difficult to test or extend

## When Not To Use This

Do not use this skill when:

- a simple procedural implementation is clearer and stable
- SOLID language is being used to justify speculative abstraction
- the project is not object-oriented and another design model applies
- repository architecture standards define a more specific pattern

## Core Principles

- Single Responsibility: a unit should have one clear reason to change.
- Open/Closed: code should support expected extension without unsafe modification.
- Liskov Substitution: subclasses or implementations must honor the contract they replace.
- Interface Segregation: clients should depend only on behavior they use.
- Dependency Inversion: high-level policy should not depend directly on low-level details.
- SOLID is a design aid, not a checklist for adding interfaces everywhere.

## Recommended Practices

- Start with the concrete design, then extract abstractions when variation is real.
- In Java, define interfaces around stable capabilities, not around every class by default.
- Keep service classes focused on business workflows rather than persistence, mapping, validation, and transport all at once.
- Use constructor injection for required dependencies.
- Keep implementations substitutable by documenting and testing shared contracts.
- Split broad interfaces when callers use only unrelated subsets of methods.
- Prefer composition over inheritance unless subtype behavior is genuinely substitutable.
- Let tests reveal design friction before adding extra layers.

## Common Mistakes

- Creating `FooService`, `FooServiceImpl`, and `IFooService` for every class without a real alternate implementation.
- Treating Single Responsibility as "one method per class" instead of one reason to change.
- Violating Liskov Substitution by throwing unsupported-operation exceptions in subclasses.
- Using inheritance to reuse code when composition would be clearer.
- Hiding dependencies in service locators or static access.
- Splitting interfaces so aggressively that the design becomes hard to navigate.

## Anti-Patterns

- Interface-per-class architecture with no meaningful abstraction.
- Abstract base classes full of shared mutable state.
- Subclasses that silently weaken validation or security behavior.
- God services that coordinate every application concern.
- Dependency injection used to obscure instead of clarify dependencies.
- Applying SOLID retroactively as jargon without improving changeability.

## Example Implementation Guidance

When reviewing Java code for SOLID fit, look for responsibilities and reasons to change.

Example:

```java
public class InvoiceService {
    private final InvoiceRepository invoices;
    private final PaymentGateway payments;
    private final InvoicePdfRenderer renderer;

    public InvoiceService(
            InvoiceRepository invoices,
            PaymentGateway payments,
            InvoicePdfRenderer renderer) {
        this.invoices = invoices;
        this.payments = payments;
        this.renderer = renderer;
    }

    public PaidInvoice pay(InvoiceId id, PaymentMethod method) {
        Invoice invoice = invoices.requireOpen(id);
        PaymentReceipt receipt = payments.charge(invoice.total(), method);
        return invoices.markPaid(invoice.id(), receipt.id());
    }
}
```

This design is easier to test because high-level payment workflow depends on abstractions for persistence and payment. It still avoids creating interfaces unless `InvoiceRepository`, `PaymentGateway`, or `InvoicePdfRenderer` represent real boundaries.

For AI coding assistants:

- identify the specific SOLID pressure before changing code
- prefer one targeted refactor over introducing a full pattern stack
- preserve behavior and contracts during refactoring
- call out where a proposed abstraction is speculative
- recommend tests for substitutability and interface contracts

## Example Prompts For AI Assistants

```md
Use the SOLID Principles Skill to review this Java service. Focus on responsibilities, dependency direction, and whether the interfaces are justified.
```

```md
Apply the SOLID Principles Skill to propose a minimal refactor that makes this class easier to test without adding speculative abstractions.
```

```md
Use the SOLID Principles Skill to check whether this subclass can safely replace its parent in existing call sites.
```

## Review Checklist

Before accepting the design, confirm:

- [ ] Each class has a clear reason to change.
- [ ] Interfaces represent stable boundaries or real variation.
- [ ] Implementations honor their contracts.
- [ ] Dependencies point toward policy rather than infrastructure details.
- [ ] Callers are not forced to depend on methods they do not use.
- [ ] Inheritance is substitutable and justified.
- [ ] Tests cover important contracts and extension points.
- [ ] Added abstractions reduce real design pressure.

## Related Skills

- [Clean Code Skill](clean-code.md)
- [Refactoring Skill](refactoring.md)
- [Code Smells Skill](code-smells.md)
- [Testing Pyramid Skill](testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
