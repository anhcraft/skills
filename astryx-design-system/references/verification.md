# Verification checklist

## Build and inspect

- Run the target package's configured checks relevant to the change. For example, run lint, formatting checks, typechecking, and build scripts where defined. A database check belongs to a change that actually touches migrations and has that project check.
- Use the Doctor workflow in [CLI and theming](cli-and-theming.md). Reread the diff for component API mistakes, unnecessary layout wrappers, hardcoded values where tokens exist, and generated styles the app's compiler cannot process.

## Check the running route

- Test narrow and wide widths and the point where groups wrap. Check shared edges, reading order, clipping, page overflow, touch targets, and the primary action. Include realistic long titles or labels when they can change the layout.
- Use the normal entry point and relevant access roles. Exercise the main action and affected loading, empty, error, and success states. Check that a retry preserves form values when possible and that feedback appears near the action. Verify that shareable filters restore on reload and respond to browser navigation where supported.
- Target WCAG 2.2 AA. Inspect landmarks, heading order, accessible names, field associations, and text alternatives. Check contrast, reflow, pointer target size, focus visibility, and whether sticky regions obscure focus. Check reduced-motion behavior when the work adds motion. Use text or an accessible name alongside color for status. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- Traverse controls using the keyboard. Check activation and arrow keys where appropriate, modal focus entry and containment, dismissal, and focus return to the trigger or a logical next target. Verify validation and status updates are available to assistive technology.

Summarize what ran, which routes, widths, and states were exercised, and any missing check with its reason. Passing static checks alone is insufficient evidence of browser behavior.
