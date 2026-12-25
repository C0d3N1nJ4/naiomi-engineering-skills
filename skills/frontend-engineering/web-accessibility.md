# Web Accessibility Skill

## Purpose

Design and evaluate web accessibility against applicable WCAG criteria, emphasizing semantic HTML, keyboard navigation, visible focus, accessible names and assistive-technology testing.

## When To Use This

- Reviewing WCAG accessibility, keyboard focus, forms and accessible names.
- Building accessible dialogs, navigation, controls and status messages.
- Planning automated and manual accessibility regression checks.

## When Not To Use This

- A native mobile platform requires platform-specific accessibility APIs as the primary guide.
- The task asks for legal certification; technical checks alone do not establish compliance.

## Core Principles

- Use semantic native elements before custom ARIA widgets.
- Provide equivalent operation and comprehension across input and sensory modes.
- Test actual user interaction; automation alone cannot establish conformance.

## Recommended Practices

- Use landmarks, logical headings, descriptive links and correctly associated labels.
- Ensure keyboard operation, logical focus order and visible focus; restore focus after modal dialog dismissal.
- Provide meaningful alternative text when images convey information; use decorative alternatives appropriately.
- Check contrast, zoom/reflow, responsive targets and reduced-motion preferences against the agreed criteria.
- Associate errors with fields and announce important updates without excessive live-region noise.
- Combine automated tests with keyboard, zoom and representative screen reader checks; record criteria and findings.

## Common Mistakes

- Placeholder text is not a reliable label.
- A click handler on a div does not provide equivalent keyboard semantics.
- Passing an automated audit does not prove accessibility.

## Anti-Patterns

- Removing focus outlines without an equivalent visible indicator.
- Adding ARIA roles that contradict native element behavior.

## Example Implementation Guidance

Example: build a profile form using labels, native inputs and a submit button. Associate invalid fields with error messages, move focus deliberately on validation failure where useful, and announce the result. Test keyboard operation, focus visibility, error announcement, contrast and zoom; verify the user can complete the form without a mouse.

## Example Prompts For AI Assistants

- Review this web interface against the agreed WCAG version and level; report criteria, reproduction steps and concrete fixes.
- Implement keyboard-accessible form and dialog behavior, including labels, focus management and manual test instructions.

## Review Checklist

- [ ] Applicable WCAG version and target level are documented.
- [ ] Keyboard and focus tests cover critical journeys.
- [ ] Labels, errors, contrast and reflow are checked.
- [ ] Automation results are supplemented by manual testing.

## Related Skills

- [Frontend Architecture](frontend-architecture.md)
- [Playwright](../testing/playwright.md)

## References

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [WAI focus visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)
